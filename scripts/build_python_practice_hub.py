#!/usr/bin/env python3
"""
Reusable Skill Extraction Helpers & Single-Page Skill Practice Hub Builder.

Builds ONE clean, data-driven Skill Practice Hub (python/index.html) that shares
assets/exam_shared.css and consumes question_bank/skill_bank_data.js (sliced directly
from extracted chapter exams + Hodder textbook tasks, eliminating HTML/CSS duplication):
  - Tab 1: Code Python — Paper 4 (29 Đề • 87 Câu + 44 .txt tải xuống + Python MS 4-space)
  - Tab 2: Code Python — SGK Hodder (44 Mục Ch 14–27)
  - Tab 3: SQL Thực Chiến — Paper 1 Past Papers (Ch 10)
  - Tab 4: Pseudocode — Paper 2 Past Papers (Ch 11–14)
"""

import html as html_lib
import json
import os
import re
import unicodedata
import urllib.parse
import pymupdf

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(SCRIPT_DIR)
PY_DIR = os.path.join(WORKSPACE, "python")
os.makedirs(PY_DIR, exist_ok=True)


def url_for_root(rel_path: str) -> str:
    nfc = unicodedata.normalize("NFC", rel_path)
    return "/".join(urllib.parse.quote(seg) for seg in nfc.split("/"))


def clean_pdf_text(s: str) -> str:
    """Strip PDF control chars and normalize private-use bullet glyphs."""
    s = s.replace("\uf0b7", "•").replace("\uf0a7", "•").replace("\uf02d", "-")
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", s)


def extract_p4_ms_with_indent(ms_path: str, max_qnum: int):
    """Extract Paper 4 Mark Scheme per question, separating Python reference code with clean 4-space indentation."""
    doc = pymupdf.open(ms_path)

    full_lines = []
    for pno in range(len(doc)):
        page = doc[pno]
        p_w, p_h = page.rect.width, page.rect.height
        is_landscape = p_w > p_h
        page_spans = []
        for b in page.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for line in b["lines"]:
                raw_txt = "".join(sp["text"] for sp in line["spans"]).rstrip()
                if not raw_txt.strip():
                    continue
                x0, y0 = line["bbox"][0], line["bbox"][1]
                if is_landscape:
                    if y0 < 50 or y0 > p_h - 45:
                        continue
                else:
                    if y0 < 52 or y0 > p_h - 45:
                        continue
                st = clean_pdf_text(raw_txt.strip())
                if re.match(r"^(?:©\s*(?:UCLES|Cambridge)|9618/\d{2}|Page \d+ of \d+|BLANK PAGE|Question\s+Answer\s+Marks)", st, re.I):
                    continue
                is_bold = any("Bold" in sp.get("font", "") for sp in line["spans"])
                page_spans.append((round(y0, 1), round(x0, 1), raw_txt, is_bold, is_landscape))

        page_spans.sort(key=lambda t: (t[0], t[1]))

        cur_py_base = None
        for y0, x0, raw_txt, is_bold, isl in page_spans:
            s_check = raw_txt.strip()
            if re.match(r"^(?:Python|Python\s*3)$", s_check, re.I):
                cur_py_base = x0
            elif re.match(r"^(?:Java|VB\.NET|VB\.net|Visual Basic|Alternative|e\.g\.|Example|Marking|Note)", s_check, re.I):
                cur_py_base = None

            if cur_py_base is not None:
                base = cur_py_base
            else:
                base = 132.0 if isl else 70.0

            if x0 > base + 8:
                steps = max(1, round((x0 - base) / 22.0))
                txt = ("    " * min(6, steps)) + clean_pdf_text(raw_txt.lstrip())
            elif cur_py_base is not None:
                txt = clean_pdf_text(raw_txt.rstrip())
            else:
                txt = clean_pdf_text(raw_txt.strip())
            full_lines.append((round(x0, 1), txt, is_bold, isl))

    q_col_max = 128.0
    m_col_min = 665.0
    starts = []
    for i, (x0, txt, is_bold, isl) in enumerate(full_lines):
        s = txt.strip()
        if x0 <= q_col_max and re.match(r"^(\d{1,2})\([a-z]+\)", s):
            qnum = int(re.match(r"^(\d{1,2})", s).group(1))
            if 1 <= qnum <= max_qnum + 2:
                starts.append((i, qnum, s))

    grouped = {}
    for idx, (start_i, qnum, p_lbl) in enumerate(starts):
        end_i = starts[idx + 1][0] if idx + 1 < len(starts) else len(full_lines)
        part_lines = []
        marks = ""
        for j in range(start_i, end_i):
            x0, txt, _, isl = full_lines[j]
            s = txt.strip()
            m_min = m_col_min if isl else 470.0
            if j == start_i and x0 <= q_col_max:
                continue
            if x0 >= m_min and re.match(r"^\d{1,2}$", s):
                marks = s if not marks else f"{marks}+{s}"
            elif x0 <= q_col_max and re.match(r"^(\d{1,2})\([a-z]+", s):
                continue
            else:
                part_lines.append(txt)
        grouped.setdefault(qnum, []).append({"part": p_lbl, "marks": marks, "raw_lines": part_lines})

    parsed_by_q = {}
    for qnum, parts in grouped.items():
        out_parts = []
        for p in parts:
            mode = "CRITERIA"
            criteria = []
            py_lines = []
            for ln in p["raw_lines"]:
                s = ln.strip()
                if not s:
                    continue
                if re.match(r"^Java(?:\s+solution)?$", s, re.I):
                    mode = "JAVA"
                    continue
                if re.match(r"^(?:VB\.NET|VB\.net|Visual Basic)$", s, re.I):
                    mode = "VB"
                    continue
                if re.match(r"^(?:Python|Python\s*3)$", s, re.I):
                    mode = "PYTHON"
                    continue
                if re.match(r"^(?:e\.g\.|Example screenshot|Screenshot|1 mark (?:each|for|per))", s, re.I) and mode in ("JAVA", "VB"):
                    mode = "CRITERIA"
                if mode == "PYTHON":
                    if re.match(r"^(?:e\.g\.|1 mark |Example output|Marking note|For example)", s, re.I):
                        mode = "CRITERIA"
                        criteria.append(s)
                    else:
                        py_lines.append(ln)
                elif mode == "CRITERIA":
                    criteria.append(s)
            out_parts.append({
                "part": p["part"],
                "marks": p["marks"],
                "criteria": criteria,
                "python_code": py_lines,
            })
        parsed_by_q[qnum] = out_parts
    return parsed_by_q


def classify_p4_topic(text: str, py_code: str) -> str:
    q_low = text.lower()
    combined = q_low + "\n" + py_code.lower()
    if re.search(r"\b(?:recursion|recursive|base case)\b", q_low):
        return "Recursion"
    if re.search(r"\b(?:class\s+\w+|__init__|super\(\)|inheritance|subclass|superclass|polymorphism|encapsulation|object-oriented|oop\b)", combined):
        return "OOP"
    if re.search(r"\b(?:stack|queue|circular queue|linked list|binary tree|rootpointer|headpointer|tailpointer|freepointer|hash table|enqueue|dequeue|push|pop)\b", combined):
        return "ADTs"
    for m in re.finditer(r"(?m)^def\s+([A-Za-z_]\w*)\s*\([^)]*\):((?:\n[ \t]+[^\n]+)+)", py_code):
        fn_name, body = m.group(1), m.group(2)
        if fn_name not in ("main", "Main") and re.search(rf"\b{re.escape(fn_name)}\s*\(", body):
            return "Recursion"
    if re.search(r"\b(?:pickle|open\(|\.txt\b|eof\b|try:|except|ioerror|filenotfounderror|eoferror|exception)\b", combined):
        return "Files & Exceptions"
    return "Arrays, Search & Sort"


def extract_textbook_python_tasks():
    """Extract practical coding TASKs and Exam-style questions from Hodder Chapters 14, 23, 24, 26, 27."""
    target_chapters = [
        (14, "Chapter 14: Programming & Data Representation (Python Foundations)", "chapter_reviews/Chapter14_Review_Programming.html", "revisions/by_chapter/Chapter14_Revision_Programming_and_Built_in_Functions.html"),
        (23, "Chapter 23: Algorithms & ADTs (Search, Sort, Stack, Queue, LinkedList, BST)", "chapter_reviews/Chapter23_Review_Algorithms.html", "revisions/by_chapter/Chapter23_Revision_Algorithms_and_ADTs.html"),
        (24, "Chapter 24: Recursion", "chapter_reviews/Chapter24_Review_Recursion.html", "revisions/by_chapter/Chapter24_Revision_Recursion.html"),
        (26, "Chapter 26: File Processing & Exception Handling (Binary/Random/Try-Except)", "chapter_reviews/Chapter26_Review_File_Processing_and_Exception_Handling.html", "revisions/by_chapter/Chapter26_Revision_File_Processing_and_Exceptions.html"),
        (27, "Chapter 27: Object-Oriented Programming (Classes, Inheritance, Containment)", "chapter_reviews/Chapter27_Review_Object_Oriented_Programming.html", "revisions/by_chapter/Chapter27_Revision_Object_Oriented_Programming.html"),
    ]
    items = []
    for ch_num, ch_title, rev_href, revision_href in target_chapters:
        pdf_rel = f"book/chapter{ch_num}.pdf"
        doc = pymupdf.open(os.path.join(WORKSPACE, pdf_rel))
        for pno, page in enumerate(doc):
            txt = clean_pdf_text(page.get_text())
            for m in re.finditer(r"(?m)^(TASK\s+\d{2}\.\d{2})\b(.*?)(?=\n(?:TASK\s+\d|WORKED EXAMPLE|\d{2}\.\d{2}\s+[A-Z]|Reflection Point|Summary|Exam-style Questions|$))", txt, re.S):
                tid = m.group(1).strip()
                body = re.sub(r"\n{3,}", "\n\n", m.group(2).strip())
                if len(body) < 30:
                    continue
                items.append({
                    "kind": "TASK",
                    "ch": ch_num,
                    "ch_title": ch_title,
                    "id": tid,
                    "page": pno + 1,
                    "pdf_rel": pdf_rel,
                    "review_href": rev_href,
                    "revision_href": revision_href,
                    "body": body,
                })
            if "Exam-style Questions" in txt:
                idx = txt.find("Exam-style Questions")
                ebody = txt[idx + len("Exam-style Questions"):].strip()
                for p2 in range(pno + 1, len(doc)):
                    ebody += "\n" + clean_pdf_text(doc[p2].get_text())
                ebody = re.sub(r"\n{3,}", "\n\n", ebody.strip())
                if len(ebody) > 60:
                    items.append({
                        "kind": "EXAM_STYLE",
                        "ch": ch_num,
                        "ch_title": ch_title,
                        "id": f"Ch {ch_num:02d} End-of-Chapter Exam Questions",
                        "page": pno + 1,
                        "pdf_rel": pdf_rel,
                        "review_href": rev_href,
                        "revision_href": revision_href,
                        "body": ebody,
                    })
                break
    return items


def build_txt_drawer_html(paper_id: str, txt_files: list, manifest: dict, path_prefix: str = "") -> tuple[str, str]:
    """Shared HTML builder for Paper 4 .txt download buttons and preview drawers.
    path_prefix='' for python/index.html, path_prefix='../../python/' for exam/by_chapter/*.html.
    """
    if not txt_files:
        return "", ""
    badges = []
    preview_items = []
    files_map = manifest.get("files", {})
    out_only = set(manifest.get("output_only", []))

    for fn in txt_files:
        key = f"{paper_id}/{fn}"
        if key in files_map:
            meta = files_map[key]
            href = path_prefix + meta["rel_path"]
            blank_note = " (trống)" if meta.get("is_blank") else ""
            badges.append(
                f'<a class="q-file-dl" href="{html_lib.escape(href)}" download="{html_lib.escape(fn)}" '
                f'title="Tải file dữ liệu {html_lib.escape(fn)} ({meta["lines"]} dòng)">⬇ {html_lib.escape(fn)}{blank_note}</a>'
            )
            pre_body = (
                "(File trống sẵn để chương trình Python của bạn ghi dữ liệu vào)"
                if meta.get("is_blank")
                else meta.get("preview", "")
            )
            preview_items.append(
                f'<div class="txt-item">'
                f'<div class="txt-item-head">'
                f'<span class="txt-item-meta">📄 {html_lib.escape(fn)} • {meta["lines"]} dòng • {meta["bytes"]} bytes</span>'
                f'<a class="q-file-dl" href="{html_lib.escape(href)}" download="{html_lib.escape(fn)}">⬇ Tải {html_lib.escape(fn)}</a>'
                f'</div>'
                f'<pre class="txt-pre">{html_lib.escape(pre_body)}</pre>'
                f'</div>'
            )
        elif key in out_only:
            badges.append(f'<span class="q-file-out" title="File đầu ra do code Python của bạn tự tạo khi chạy">📤 Output: {html_lib.escape(fn)}</span>')
            preview_items.append(
                f'<div class="txt-item">'
                f'<div class="txt-item-head">'
                f'<span class="txt-item-meta">📤 {html_lib.escape(fn)} — File Output (tự tạo khi chạy code Python)</span>'
                f'</div>'
                f'</div>'
            )
        else:
            badges.append(f'<span class="q-file-out">📄 {html_lib.escape(fn)}</span>')

    drawer_html = f'<div class="txt-drawer" data-cnt="{len(txt_files)}">{"".join(preview_items)}</div>' if preview_items else ""
    return "".join(badges), drawer_html


def format_p4_ms_html(parts: list) -> str:
    if not parts:
        return '<div class="ms-empty">Xem hướng dẫn chi tiết trong MS PDF gốc ở nút góc trên.</div>'
    blocks = []
    for p in parts:
        plbl = html_lib.escape(p["part"])
        mk = html_lib.escape(p["marks"] or "—")
        crit_html = "<br>".join(html_lib.escape(c) for c in p["criteria"])
        crit_box = f'<div class="ms-crit">{crit_html}</div>' if crit_html else ''
        py_code = "\n".join(p["python_code"]).strip()
        py_box = f'<pre class="py-ms-code">{html_lib.escape(py_code)}</pre>' if py_code else '<div style="font-size:12.5px;color:#475569;"><em>(Phần này là ảnh chụp kết quả test / đáp án mô tả — xem MS PDF gốc)</em></div>'
        blocks.append(
            f'<div class="ms-part-box">'
            f'<div class="ms-part-head"><span>Part {plbl}</span><span>[{mk} marks]</span></div>'
            f'{crit_box}{py_box}</div>'
        )
    return "\n".join(blocks)


def build_unified_skill_shell(summary: dict):
    """Write ONE compact, data-driven python/index.html shell that reuses exam_shared.css + skill_bank_data.js."""
    p4_cnt = summary["python_p4_count"]
    p4_mks = summary["python_p4_marks"]
    sgk_cnt = summary["python_sgk_count"]
    sql_cnt = summary["sql_count"]
    pseudo_cnt = summary["pseudocode_count"]
    txt_cnt = summary["source_txt_count"]

    html = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cambridge CS 9618 — Trung Tâm Luyện Skill Code (Python • SQL • Pseudocode)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/exam_shared.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js" onload="renderAllMath()"></script>
</head>
<body>
<div class="container">
  <div class="top-nav">
    <div class="nav-links">
      <a class="nav-pill" href="../index.html">🏠 Dashboard Chính</a>
      <a class="nav-pill" href="../practice/Cambridge_9618_SQL_DDL_DML_Master_Guide.html">🧪 Live SQL Sandbox</a>
      <a class="nav-pill" href="../practice/Cambridge_9618_Pseudocode_Master_Syntax_Guide.html">🧭 Pseudocode vs Python</a>
      <a class="nav-pill" href="python_cheatsheet.html">⚡ Python Cheatsheet</a>
      <a class="nav-pill" href="day_1_exercises.html">🔥 Day 1 Drills</a>
    </div>
  </div>

  <header class="py-hero">
    <h1>🐍 Trung Tâm Luyện Kỹ Năng Code &amp; Thuật Toán — Cambridge 9618 (2021–2026)</h1>
    <div class="hero-sub">Tái sử dụng chung 1 bộ dữ liệu &amp; giao diện từ kho đề theo chương: lọc nhanh theo đúng kỹ năng cần luyện (<strong>Python Paper 4</strong> kèm <code>.txt</code> tải trực tiếp, <strong>Python SGK</strong>, <strong>SQL Paper 1</strong>, <strong>Pseudocode Paper 2</strong>).</div>
    <div class="hero-stats">
      <span class="stat-tag">🐍 {p4_cnt} Câu Python P4 ({p4_mks} Marks)</span>
      <span class="stat-tag">⬇ {txt_cnt} File .txt Sẵn Dữ Liệu</span>
      <span class="stat-tag">📘 {sgk_cnt} Bài Python SGK</span>
      <span class="stat-tag">🗄️ {sql_cnt} Câu SQL (P1)</span>
      <span class="stat-tag">📐 {pseudo_cnt} Câu Pseudocode (P2)</span>
    </div>
  </header>

  <div class="skill-tabs" id="skillTabs">
    <button class="skill-tab active" data-skill="python_p4" onclick="switchSkill('python_p4')">🐍 Python Paper 4 <span class="tab-cnt">{p4_cnt}</span></button>
    <button class="skill-tab" data-skill="python_sgk" onclick="switchSkill('python_sgk')">📘 Python SGK (Ch 14–27) <span class="tab-cnt">{sgk_cnt}</span></button>
    <button class="skill-tab" data-skill="sql" onclick="switchSkill('sql')">🗄️ SQL (Paper 1 Ch 10) <span class="tab-cnt">{sql_cnt}</span></button>
    <button class="skill-tab" data-skill="pseudocode" onclick="switchSkill('pseudocode')">📐 Pseudocode (Paper 2) <span class="tab-cnt">{pseudo_cnt}</span></button>
  </div>

  <div class="toolbar">
    <div class="tb-group">
      <select id="primaryFilter" class="tb-select" onchange="applySkillFilters()"></select>
      <select id="secondaryFilter" class="tb-select" onchange="applySkillFilters()"></select>
      <input id="kwSearch" class="tb-input" type="text" placeholder="🔍 Lọc theo từ khóa, tên file .txt, lớp..." oninput="applySkillFilters()">
    </div>
    <div class="tb-group">
      <span id="skillTimer" class="timer-pill">00:00:00</span>
      <button id="timerToggleBtn" class="tb-btn" onclick="toggleTimer(this)">▶ Bấm giờ</button>
      <button class="tb-btn" onclick="resetTimer()">↺</button>
      <button class="tb-btn" id="toggleAllMsBtn" onclick="toggleAllMs(this)">👁️ Hiện toàn bộ Đáp Án</button>
      <button class="tb-btn export" onclick="exportSkillWork()">📥 Xuất bài làm</button>
    </div>
  </div>

  <div class="filter-info" id="visibleStats">Đang tải ngân hàng bài tập...</div>
  <div id="cardsContainer"></div>

  <section class="tools-strip">
    <h2>📦 Bộ File Code Mẫu `.py` &amp; Công Cụ Bổ Trợ Cũ</h2>
    <div class="hub-grid">
      <div class="hub-card">
        <h3>📄 9618/41/O/N/22 Q1 — Bubble Sort</h3>
        <p>Đọc IntegerData.txt, đếm số lần xuất hiện và sắp xếp Bubble Sort.</p>
        <div class="nav-links">
          <a class="pdf-link" href="cambridge_q1_starter.py" download>📥 Starter .py</a>
          <a class="pdf-link" href="cambridge_q1_solution.py" target="_blank">✅ Solution .py</a>
          <a class="pdf-link" href="IntegerData.txt" target="_blank">📄 Data .txt</a>
        </div>
      </div>
      <div class="hub-card">
        <h3>🧬 9618/41/O/N/22 Q2 — OOP Character</h3>
        <p>Thiết kế Class Character, Getter/Setter và di chuyển tọa độ.</p>
        <div class="nav-links">
          <a class="pdf-link" href="cambridge_q2_starter.py" download>📥 Starter .py</a>
          <a class="pdf-link" href="cambridge_q2_solution.py" target="_blank">✅ Solution .py</a>
        </div>
      </div>
      <div class="hub-card">
        <h3>🛡️ Log Analyzer &amp; Security Drill</h3>
        <p>Bài tập File I/O &amp; Dictionary phân tích server_logs.txt.</p>
        <div class="nav-links">
          <a class="pdf-link" href="procedural_starter.py" download>📥 Starter .py</a>
          <a class="pdf-link" href="procedural_solution.py" target="_blank">✅ Solution .py</a>
          <a class="pdf-link" href="server_logs.txt" target="_blank">📄 Logs .txt</a>
        </div>
      </div>
      <div class="hub-card">
        <h3>🏗️ OOP Fleet Capstone</h3>
        <p>Dự án Encapsulation, Inheritance &amp; vehicles_input.txt.</p>
        <div class="nav-links">
          <a class="pdf-link" href="capstone_starter.py" download>📥 Starter .py</a>
          <a class="pdf-link" href="capstone_solution.py" target="_blank">✅ Solution .py</a>
          <a class="pdf-link" href="vehicles_input.txt" target="_blank">📄 Input .txt</a>
        </div>
      </div>
    </div>
  </section>
</div>

<script src="../question_bank/skill_bank_data.js"></script>
<script>
const SKILL_DB = window.SKILL_BANK_DATA || {{ python_p4: [], python_sgk: [], sql: [], pseudocode: [], txt_manifest: {{}} }};
let currentSkill = 'python_p4';
let allMsVisible = false;
let timerSec = 0;
let timerHandle = null;

function renderAllMath() {{
  if (typeof renderMathInElement === 'function') {{
    renderMathInElement(document.body, {{
      delimiters: [
        {{left: "$$", right: "$$", display: true}},
        {{left: "$", right: "$", display: false}},
        {{left: "\\\\[", right: "\\\\]", display: true}},
        {{left: "\\\\(", right: "\\\\)", display: false}}
      ],
      throwOnError: false,
      ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
    }});
  }}
}}

function escHtml(s) {{
  return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}}

function formatQuestionBody(raw) {{
  const lines = String(raw || '').split(/\\r?\\n/);
  const out = [];
  let inCode = false;
  const codeRe = /^(?:DECLARE|CONSTANT|TYPE|ENDTYPE|CLASS|ENDCLASS|PUBLIC|PRIVATE|PROCEDURE|ENDPROCEDURE|FUNCTION|ENDFUNCTION|IF\\s+.*\\s+THEN|ENDIF|ELSE|FOR\\s+.*\\s+TO|NEXT\\s+|WHILE\\s+|ENDWHILE|REPEAT|UNTIL|CASE\\s+OF|ENDCASE|OPENFILE|READFILE|WRITEFILE|CLOSEFILE|CALL\\s+|RETURN\\s+|OUTPUT\\s+|INPUT\\s+|TRY|EXCEPT|CATCH|FINALLY|def\\s+|class\\s+|for\\s+|while\\s+|if\\s+|import\\s+|SELECT\\s+|FROM\\s+|WHERE\\s+|CREATE\\s+TABLE|INSERT\\s+INTO|ALTER\\s+TABLE|UPDATE\\s+)/;
  for (const ln of lines) {{
    const s = ln.trim();
    if (!s) {{
      if (inCode) {{ out.push('</pre>'); inCode = false; }}
      continue;
    }}
    const isCode = codeRe.test(s) || s.includes('←') || s.includes('<--') || /^\\s{{4,}}/.test(ln);
    if (isCode) {{
      if (!inCode) {{ out.push('<pre class="q-code">'); inCode = true; }}
      out.push(escHtml(ln));
    }} else {{
      if (inCode) {{ out.push('</pre>'); inCode = false; }}
      let esc = escHtml(s);
      esc = esc.replace(/^(\\([a-z]+\\)|\\([ivx]+\\))/i, '<strong class="q-part">$1</strong>');
      esc = esc.replace(/\\[(\\d{{1,2}})\\]/g, '<span class="q-marks-inline">[$1]</span>');
      out.push(`<p>${{esc}}</p>`);
    }}
  }}
  if (inCode) out.push('</pre>');
  return out.join('\\n');
}}

function renderTxtBadgesAndDrawer(paperId, txtFiles) {{
  if (!txtFiles || !txtFiles.length) return {{ badges: '', drawer: '', btn: '' }};
  const filesMap = (SKILL_DB.txt_manifest && SKILL_DB.txt_manifest.files) || {{}};
  const outOnly = new Set((SKILL_DB.txt_manifest && SKILL_DB.txt_manifest.output_only) || []);
  const badges = [];
  const items = [];

  for (const fn of txtFiles) {{
    const key = `${{paperId}}/${{fn}}`;
    if (filesMap[key]) {{
      const meta = filesMap[key];
      const href = meta.rel_path;
      const blankNote = meta.is_blank ? ' (trống)' : '';
      badges.push(`<a class="q-file-dl" href="${{escHtml(href)}}" download="${{escHtml(fn)}}" title="Tải file dữ liệu ${{escHtml(fn)}} (${{meta.lines}} dòng)">⬇ ${{escHtml(fn)}}${{blankNote}}</a>`);
      const preBody = meta.is_blank ? '(File trống sẵn để chương trình Python của bạn ghi dữ liệu vào)' : (meta.preview || '');
      items.push(`<div class="txt-item"><div class="txt-item-head"><span class="txt-item-meta">📄 ${{escHtml(fn)}} • ${{meta.lines}} dòng • ${{meta.bytes}} bytes</span><a class="q-file-dl" href="${{escHtml(href)}}" download="${{escHtml(fn)}}">⬇ Tải ${{escHtml(fn)}}</a></div><pre class="txt-pre">${{escHtml(preBody)}}</pre></div>`);
    }} else if (outOnly.has(key)) {{
      badges.push(`<span class="q-file-out" title="File đầu ra do code của bạn tự tạo khi chạy">📤 Output: ${{escHtml(fn)}}</span>`);
      items.push(`<div class="txt-item"><div class="txt-item-head"><span class="txt-item-meta">📤 ${{escHtml(fn)}} — File Output (tự tạo khi chạy code Python)</span></div></div>`);
    }} else {{
      badges.push(`<span class="q-file-out">📄 ${{escHtml(fn)}}</span>`);
    }}
  }}
  return {{
    badges: badges.join(''),
    btn: `<button class="txt-toggle-btn" onclick="toggleTxtDrawer(this)">📄 Xem trước dữ liệu .txt (${{txtFiles.length}})</button>`,
    drawer: `<div class="txt-drawer" data-cnt="${{txtFiles.length}}">${{items.join('')}}</div>`
  }};
}}

function renderMsDrawerHtml(item) {{
  if (currentSkill === 'python_p4') {{
    const parts = item.ms_parts || [];
    if (!parts.length) return '<div class="ms-empty">Xem hướng dẫn chi tiết trong MS PDF gốc ở nút góc trên.</div>';
    return parts.map(p => {{
      const crit = (p.criteria || []).map(c => escHtml(c)).join('<br>');
      const critBox = crit ? `<div class="ms-crit">${{crit}}</div>` : '';
      const py = (p.python_code || []).join('\\n').trim();
      const pyBox = py ? `<pre class="py-ms-code">${{escHtml(py)}}</pre>` : '<div style="font-size:12.5px;color:#475569;"><em>(Ảnh chụp kết quả test / mô tả — xem MS PDF gốc)</em></div>';
      return `<div class="ms-part-box"><div class="ms-part-head"><span>Part ${{escHtml(p.part)}}</span><span>[${{escHtml(p.marks || '—')}} marks]</span></div>${{critBox}}${{pyBox}}</div>`;
    }}).join('');
  }}
  const entries = item.ms_entries || [];
  if (!entries.length) return '<div class="ms-empty">Xem hướng dẫn đáp án chi tiết trong file MS PDF hoặc Chương Review tương ứng.</div>';
  const rows = entries.map(e => {{
    const lines = (e.lines || []).map(l => escHtml(l)).join('<br>') || '<em>Xem MS PDF gốc</em>';
    return `<tr><td class="ms-part">${{escHtml(e.part)}}</td><td>${{lines}}</td><td class="ms-mk">${{escHtml(e.marks || '—')}}</td></tr>`;
  }}).join('');
  return `<div class="table-scroll"><table class="ms-table"><thead><tr><th style="width:12%">Part</th><th>Mark Scheme Answer &amp; Scoring Points</th><th style="width:10%">Marks</th></tr></thead><tbody>${{rows}}</tbody></table></div>`;
}}

function populateSkillFilters(skill) {{
  const items = SKILL_DB[skill] || [];
  const pSel = document.getElementById('primaryFilter');
  const sSel = document.getElementById('secondaryFilter');
  document.getElementById('kwSearch').value = '';

  if (skill === 'python_p4') {{
    const topics = ['OOP', 'ADTs', 'Recursion', 'Files & Exceptions', 'Arrays, Search & Sort'];
    pSel.innerHTML = `<option value="ALL">Tất cả Chủ Đề (${{items.length}} câu)</option>` +
      topics.map(t => `<option value="${{escHtml(t)}}">${{escHtml(t)}} (${{items.filter(x => x.topic === t).length}})</option>`).join('');
    const yrs = [...new Set(items.map(x => x.year))].sort((a, b) => b - a);
    sSel.innerHTML = `<option value="ALL">Tất cả năm (2021–2026)</option>` +
      yrs.map(y => `<option value="${{y}}">Năm ${{y}}</option>`).join('');
  }} else if (skill === 'python_sgk') {{
    const chs = [...new Set(items.map(x => x.ch))].sort((a, b) => a - b);
    pSel.innerHTML = `<option value="ALL">Tất cả chương SGK (${{items.length}} bài)</option>` +
      chs.map(c => `<option value="${{c}}">Chapter ${{String(c).padStart(2, '0')}}</option>`).join('');
    sSel.innerHTML = `<option value="ALL">Tất cả loại bài</option><option value="TASK">Programming TASKs</option><option value="EXAM_STYLE">Exam-style SGK</option>`;
  }} else if (skill === 'sql') {{
    pSel.innerHTML = `<option value="ALL">Tất cả dạng SQL (${{items.length}} câu)</option><option value="DDL">DDL (CREATE/ALTER/KEY)</option><option value="DML">DML (SELECT/JOIN/COUNT)</option>`;
    const yrs = [...new Set(items.map(x => x.year))].sort((a, b) => b - a);
    sSel.innerHTML = `<option value="ALL">Tất cả năm</option>` + yrs.map(y => `<option value="${{y}}">Năm ${{y}}</option>`).join('');
  }} else {{
    const chs = [...new Set(items.map(x => x.ch))].sort((a, b) => a - b);
    pSel.innerHTML = `<option value="ALL">Tất cả chương P2 (${{items.length}} câu)</option>` +
      chs.map(c => `<option value="${{c}}">Chapter ${{String(c).padStart(2, '0')}}</option>`).join('');
    const yrs = [...new Set(items.map(x => x.year))].sort((a, b) => b - a);
    sSel.innerHTML = `<option value="ALL">Tất cả năm</option>` + yrs.map(y => `<option value="${{y}}">Năm ${{y}}</option>`).join('');
  }}
}}

function renderActiveSkillCards() {{
  const items = SKILL_DB[currentSkill] || [];
  const box = document.getElementById('cardsContainer');
  allMsVisible = false;
  document.getElementById('toggleAllMsBtn').textContent = '👁️ Hiện toàn bộ Đáp Án';

  const html = items.map((it, idx) => {{
    if (currentSkill === 'python_sgk') {{
      const qid = `BK_CH${{String(it.ch).padStart(2, '0')}}_${{it.id.replace(/\\s+/g, '_')}}`;
      const pdfHref = '../' + it.pdf_rel + '#page=' + it.page;
      const revHref = '../' + it.review_href;
      const revsHref = '../' + it.revision_href;
      const bCls = it.kind === 'TASK' ? 'q-topic' : 'q-marks';
      const kLbl = it.kind === 'TASK' ? '📘 Programming TASK' : '📝 Exam-style SGK';
      return `<article class="q-card" data-p="${{it.ch}}" data-s="${{it.kind}}" data-marks="0">
        <div class="q-head">
          <div class="q-badges">
            <span class="q-num">#${{idx + 1}}</span>
            <span class="q-src">${{escHtml(it.id)}} (Ch ${{String(it.ch).padStart(2, '0')}} • p.${{it.page}})</span>
            <span class="${{bCls}}">${{kLbl}}</span>
          </div>
          <div class="q-pdf-links">
            <a class="pdf-link" href="${{pdfHref}}" target="_blank">📕 SGK PDF (p.${{it.page}})</a>
            <a class="pdf-link" href="${{revHref}}" target="_blank">📖 Review</a>
            <a class="pdf-link" href="${{revsHref}}" target="_blank">🧠 Revision</a>
          </div>
        </div>
        <div class="q-body">${{formatQuestionBody(it.body)}}</div>
        <div class="q-work">
          <div class="editor-label"><span>🐍 Code Python của bạn (${{escHtml(qid)}} • Tab = 4 spaces • Tự lưu)</span></div>
          <textarea class="q-textarea code-dark" data-qid="${{escHtml(qid)}}" placeholder="# Viết code Python cho ${{escHtml(it.id)}} tại đây..."></textarea>
        </div>
      </article>`;
    }}

    const qid = `${{it.paper_id}}_Q${{it.qnum}}`;
    const qpHref = '../' + it.qp_pdf + '#page=' + it.start_page;
    const msHref = '../' + it.ms_pdf;
    const isPy = currentSkill === 'python_p4';
    const isSql = currentSkill === 'sql';
    const txtInfo = isPy ? renderTxtBadgesAndDrawer(it.paper_id, it.txt_files) : {{ badges: '', btn: '', drawer: '' }};
    const topicBadge = isPy
      ? `<span class="q-topic">${{escHtml(it.topic)}}</span>`
      : (isSql ? `<span class="q-topic">${{escHtml(it.sql_kind)}}</span>` : `<span class="q-topic">Ch ${{String(it.ch).padStart(2, '0')}}</span>`);
    const pVal = isPy ? it.topic : (isSql ? it.sql_kind : String(it.ch));
    const sVal = String(it.year);
    const taCls = isPy ? 'q-textarea code-dark' : 'q-textarea';
    const msBtnLbl = isPy ? '🐍 Xem Đáp Án & Python Mark Scheme' : '👁️ Xem Mark Scheme chính thức';
    const placeholder = isPy ? `# Viết lời giải Python 3 cho ${{qid}} tại đây...` : (isSql ? `-- Viết câu lệnh SQL cho ${{qid}} tại đây...` : `// Viết Pseudocode Cambridge 9618 cho ${{qid}} tại đây...`);

    return `<article class="q-card" data-p="${{escHtml(pVal)}}" data-s="${{escHtml(sVal)}}" data-marks="${{it.marks || 0}}">
      <div class="q-head">
        <div class="q-badges">
          <span class="q-num">Bài ${{idx + 1}}</span>
          <span class="q-src">${{escHtml(it.paper_id)}} • Q${{it.qnum}} (${{escHtml(it.season_name)}} ${{it.year}} • P${{it.paper}}${{it.variant}})</span>
          ${{topicBadge}}
          <span class="q-marks">[${{it.marks || 0}} marks]</span>
          ${{txtInfo.badges}}
        </div>
        <div class="q-pdf-links">
          <a class="pdf-link" href="${{qpHref}}" target="_blank">📄 QP PDF (p.${{it.start_page}})</a>
          <a class="pdf-link" href="${{msHref}}" target="_blank">🔑 MS PDF</a>
        </div>
      </div>
      <div class="q-body">${{formatQuestionBody(it.text)}}</div>
      <div class="q-work">
        <div class="editor-label"><span>✍️ Bài làm (${{escHtml(qid)}} • Tab = 4 spaces • Tự lưu)</span></div>
        <textarea class="${{taCls}}" data-qid="${{escHtml(qid)}}" placeholder="${{escHtml(placeholder)}}"></textarea>
      </div>
      <div class="q-foot">
        <div class="q-foot-actions">
          <button class="ms-toggle-btn" onclick="toggleMs(this)">${{msBtnLbl}}</button>
          ${{txtInfo.btn}}
        </div>
        <span style="font-size:12px;color:#64748b;">Trang QP ${{it.start_page}}–${{it.end_page}} • ${{it.marks || 0}} marks</span>
      </div>
      ${{txtInfo.drawer}}
      <div class="ms-drawer">${{renderMsDrawerHtml(it)}}</div>
    </article>`;
  }}).join('');

  box.innerHTML = html;
  setupEditors(`cs9618_skill_${{currentSkill}}_`);
  applySkillFilters();
  renderAllMath();
}}

function applySkillFilters() {{
  const pv = document.getElementById('primaryFilter').value;
  const sv = document.getElementById('secondaryFilter').value;
  const kw = document.getElementById('kwSearch').value.trim().toLowerCase();
  const cards = document.querySelectorAll('.q-card');
  let shown = 0, mk = 0;
  cards.forEach(c => {{
    const cp = c.getAttribute('data-p');
    const cs = c.getAttribute('data-s');
    const okP = (pv === 'ALL' || cp === pv || (currentSkill === 'sql' && cp === 'BOTH'));
    const okS = (sv === 'ALL' || cs === sv);
    const okK = (!kw || c.textContent.toLowerCase().includes(kw));
    if (okP && okS && okK) {{
      c.style.display = ''; shown++; mk += parseInt(c.getAttribute('data-marks') || '0', 10);
    }} else {{
      c.style.display = 'none';
    }}
  }});
  const mkTxt = currentSkill === 'python_sgk' ? '' : ` (${{mk}} marks)`;
  document.getElementById('visibleStats').textContent = `Đang hiển thị ${{shown}} / ${{cards.length}} bài${{mkTxt}}`;
}}

function switchSkill(skill) {{
  if (!SKILL_DB[skill]) skill = 'python_p4';
  currentSkill = skill;
  document.querySelectorAll('.skill-tab').forEach(t => {{
    t.classList.toggle('active', t.getAttribute('data-skill') === skill);
  }});
  if (history.replaceState) history.replaceState(null, '', '#' + skill);
  populateSkillFilters(skill);
  renderActiveSkillCards();
}}

function setupEditors(prefix) {{
  document.querySelectorAll('.q-textarea').forEach(ta => {{
    const key = prefix + ta.getAttribute('data-qid');
    const saved = localStorage.getItem(key);
    if (saved) ta.value = saved;
    ta.addEventListener('input', () => localStorage.setItem(key, ta.value));
    ta.addEventListener('keydown', e => {{
      if (e.key === 'Tab') {{
        e.preventDefault();
        const st = ta.selectionStart, en = ta.selectionEnd;
        ta.value = ta.value.substring(0, st) + '    ' + ta.value.substring(en);
        ta.selectionStart = ta.selectionEnd = st + 4;
        localStorage.setItem(key, ta.value);
      }}
    }});
  }});
}}

function toggleMs(btn) {{
  const drawer = btn.closest('.q-card').querySelector('.ms-drawer');
  drawer.classList.toggle('open');
  const lbl = currentSkill === 'python_p4' ? '🐍 Xem Đáp Án & Python Mark Scheme' : '👁️ Xem Mark Scheme chính thức';
  btn.textContent = drawer.classList.contains('open') ? '🙈 Ẩn Đáp Án' : lbl;
}}

function toggleTxtDrawer(btn) {{
  const drawer = btn.closest('.q-card').querySelector('.txt-drawer');
  if (!drawer) return;
  drawer.classList.toggle('open');
  const cnt = drawer.getAttribute('data-cnt') || '1';
  btn.textContent = drawer.classList.contains('open') ? '🙈 Ẩn dữ liệu .txt' : `📄 Xem trước dữ liệu .txt (${{cnt}})`;
}}

function toggleAllMs(btn) {{
  allMsVisible = !allMsVisible;
  document.querySelectorAll('.ms-drawer').forEach(d => d.classList.toggle('open', allMsVisible));
  document.querySelectorAll('.ms-toggle-btn').forEach(b => {{
    const lbl = currentSkill === 'python_p4' ? '🐍 Xem Đáp Án & Python Mark Scheme' : '👁️ Xem Mark Scheme chính thức';
    b.textContent = allMsVisible ? '🙈 Ẩn Đáp Án' : lbl;
  }});
  btn.textContent = allMsVisible ? '🙈 Ẩn toàn bộ Đáp Án' : '👁️ Hiện toàn bộ Đáp Án';
}}

function formatTime(s) {{
  const h = String(Math.floor(s / 3600)).padStart(2, '0');
  const m = String(Math.floor((s % 3600) / 60)).padStart(2, '0');
  const sec = String(s % 60).padStart(2, '0');
  return h + ':' + m + ':' + sec;
}}
function toggleTimer(btn) {{
  if (timerHandle) {{ clearInterval(timerHandle); timerHandle = null; btn.textContent = '▶ Tiếp tục'; }}
  else {{
    timerHandle = setInterval(() => {{
      timerSec++;
      document.getElementById('skillTimer').textContent = formatTime(timerSec);
    }}, 1000);
    btn.textContent = '⏸ Tạm dừng';
  }}
}}
function resetTimer() {{
  if (timerHandle) {{ clearInterval(timerHandle); timerHandle = null; }}
  timerSec = 0;
  document.getElementById('skillTimer').textContent = '00:00:00';
  document.getElementById('timerToggleBtn').textContent = '▶ Bấm giờ';
}}

function exportSkillWork() {{
  const out = [`# Cambridge 9618 Skill Practice (${{currentSkill}})`, `# Elapsed: ${{document.getElementById('skillTimer').textContent}}`, ''];
  let cnt = 0;
  document.querySelectorAll('.q-textarea').forEach(ta => {{
    const val = ta.value.trim();
    if (val) {{
      cnt++;
      out.push(`# === ${{ta.getAttribute('data-qid')}} ===`);
      out.push(val);
      out.push('');
    }}
  }});
  if (!cnt) {{ alert('Bạn chưa nhập bài làm nào.'); return; }}
  const ext = currentSkill.startsWith('python') ? 'py' : (currentSkill === 'sql' ? 'sql' : 'txt');
  const blob = new Blob([out.join('\\n')], {{type: 'text/plain;charset=utf-8'}});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `Cambridge_9618_${{currentSkill}}_Practice.${{ext}}`;
  a.click();
}}

document.addEventListener('DOMContentLoaded', () => {{
  const h = (window.location.hash || '').replace('#', '');
  const initSkill = SKILL_DB[h] ? h : 'python_p4';
  switchSkill(initSkill);
}});
window.addEventListener('hashchange', () => {{
  const h = (window.location.hash || '').replace('#', '');
  if (SKILL_DB[h] && h !== currentSkill) switchSkill(h);
}});
</script>
</body>
</html>
'''
    with open(os.path.join(PY_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
