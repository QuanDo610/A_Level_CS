#!/usr/bin/env python3
"""
Build the dedicated Cambridge CS 9618 Python Practical Hub:
  1. python/paper4_practice_bank.html   (All 29 Paper 4 Exams / 87 Questions, 2021-2026 + Indented Python MS)
  2. python/textbook_python_tasks.html  (All 40 Coding TASKs + Exam-style Qs from Hodder Ch 14, 23, 24, 26, 27)
  3. python/index.html                  (Upgraded Light Academic Python Practical Hub)
  4. question_bank/json/python_practice_index.json (Stats index for build_dashboard.py)
"""

import html as html_lib
import json
import os
import re
import sys
import urllib.parse
import unicodedata
import pymupdf

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from build_chapter_exams import extract_qp_questions, clean_pdf_text
from generate_p4_source_files import generate_all as generate_p4_sources

MASTER_JSON = os.path.join(WORKSPACE, "question_bank", "json", "question_bank_master.json")
OUT_JSON = os.path.join(WORKSPACE, "question_bank", "json", "python_practice_index.json")
PY_DIR = os.path.join(WORKSPACE, "python")
os.makedirs(PY_DIR, exist_ok=True)

KATEX_HEAD = r'''<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js" onload="renderAllMath()"></script>'''

KATEX_SCRIPT = r'''function renderAllMath() {
  if (typeof renderMathInElement === 'function') {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "$", right: "$", display: false},
        {left: "\\[", right: "\\]", display: true},
        {left: "\\(", right: "\\)", display: false}
      ],
      throwOnError: false,
      ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
    });
  }
}'''


def url_for_root(rel_path: str) -> str:
    nfc = unicodedata.normalize("NFC", rel_path)
    return "/".join(urllib.parse.quote(seg) for seg in nfc.split("/"))


def extract_p4_ms_with_indent(ms_path: str, max_qnum: int):
    """
    Extract Paper 4 Mark Schemes while preserving visual indentation of Python code blocks!
    Returns {qnum: [{"part": "1(b)", "marks": "5", "criteria": [...], "python_code": [...], "other_langs": bool}, ...]}
    """
    doc = pymupdf.open(ms_path)
    started = False
    entries_by_q = {}
    cur_q = None
    cur_part = None

    for pno in range(len(doc)):
        page = doc[pno]
        plain = page.get_text()
        if "Question" in plain and ("Answer" in plain or "Marks" in plain):
            started = True
        if not started:
            continue

        mat = page.rotation_matrix
        vis_lines = []
        q_x, a_x_col, m_x, top_hdr_y = None, None, None, 9999.0

        for b in page.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for line in b["lines"]:
                raw_txt = "".join(sp["text"] for sp in line["spans"]).rstrip()
                st = raw_txt.strip()
                if not st:
                    continue
                r = pymupdf.Rect(line["bbox"]) * mat
                x0, y0 = round(r.x0, 1), round(r.y0, 1)
                if st == "Question" and x0 < 150:
                    q_x = x0 if q_x is None else min(q_x, x0)
                    if y0 < 120:
                        top_hdr_y = min(top_hdr_y, y0)
                elif st == "Marks" and x0 > 400:
                    m_x = x0 if m_x is None else max(m_x, x0)
                vis_lines.append((y0, x0, raw_txt, st))

        if q_x is None:
            q_x = 68.0
        if m_x is None:
            m_x = page.rect.width - 95.0
        if top_hdr_y == 9999.0:
            top_hdr_y = 55.0
        bottom_limit = page.rect.height - 32.0

        # Estimate base left margin of Answer column (most Answer lines align at ~115..135)
        ans_xs = [x0 for (y0, x0, _, st) in vis_lines if q_x + 42 <= x0 < m_x - 20 and top_hdr_y + 3 < y0 < bottom_limit and st not in ("Answer", "Question", "Marks")]
        a_base = min(ans_xs) if ans_xs else 127.0

        cur_py_base = None
        vis_lines.sort()
        for y0, x0, raw_txt, st in vis_lines:
            if y0 <= top_hdr_y + 3 or y0 >= bottom_limit:
                continue
            if st in ("Question", "Answer", "Marks", "PUBLISHED", "BLANK PAGE"):
                continue
            if re.match(r"^(?:©\s*(?:UCLES|Cambridge)|Page \d+ of \d+|9618/\d{2}|May/June|October/November|February/March)", st):
                continue

            if x0 < q_x + 42:
                m_part = re.match(r"^(\d{1,2})((?:\([a-z]+\)|\([ivx]+\))+)$", st)
                m_solo = re.match(r"^(\d{1,2})()$", st) if x0 >= q_x - 5 else None
                m_q = m_part or m_solo
                if m_q:
                    qn = int(m_q.group(1))
                    if (1 <= qn <= max_qnum) and (cur_q is None or (cur_q <= qn <= cur_q + 2)):
                        cur_q = qn
                        cur_part = {"part": st, "raw_lines": [], "marks": ""}
                        entries_by_q.setdefault(cur_q, []).append(cur_part)
                        cur_py_base = None
                        continue

            if cur_part is not None:
                if x0 >= m_x - 20 and re.match(r"^\d{1,2}$", st):
                    cur_part["marks"] = st if not cur_part["marks"] else cur_part["marks"] + f"+{st}"
                else:
                    cleaned = clean_pdf_text(raw_txt)
                    if re.match(r"^(?:Python|Python\s*3)$", st, re.I):
                        cur_py_base = x0
                    elif re.match(r"^(?:Java|VB\.NET|VB\.net|Visual Basic)", st, re.I):
                        cur_py_base = None
                    base = cur_py_base if cur_py_base is not None else a_base
                    lead_spaces = len(cleaned) - len(cleaned.lstrip(" "))
                    if lead_spaces <= 1 and x0 > base + 6:
                        steps = max(1, round((x0 - base) / 22.0))
                        cleaned = ("    " * steps) + cleaned.strip()
                    cur_part["raw_lines"].append(cleaned)

    # Split each part into marking criteria vs Python reference code cleanly
    parsed_by_q = {}
    for qn, parts in entries_by_q.items():
        # Merge repeated entries for the same part label (e.g. page breaks where part 1(b) continues on next page)
        merged = []
        for p in parts:
            if merged and merged[-1]["part"] == p["part"]:
                merged[-1]["raw_lines"].extend(p["raw_lines"])
                if p["marks"]:
                    merged[-1]["marks"] = p["marks"] if not merged[-1]["marks"] else merged[-1]["marks"] + f"+{p['marks']}"
            else:
                merged.append(p)

        out_parts = []
        for p in merged:
            criteria = []
            py_lines = []
            mode = "CRITERIA"  # CRITERIA, JAVA, VB, PYTHON
            for ln in p["raw_lines"]:
                s = ln.strip()
                if re.match(r"^(?:Java|Java\s*\(.*\))$", s, re.I):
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
                    # Stop if another note / screenshot section begins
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
        parsed_by_q[qn] = out_parts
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
    # Check real recursive self-call inside a function body (indented lines only before next top-level block)
    for m in re.finditer(r"(?m)^def\s+([A-Za-z_]\w*)\s*\([^)]*\):((?:\n[ \t]+[^\n]+)+)", py_code):
        fn_name, body = m.group(1), m.group(2)
        if fn_name not in ("main", "Main") and re.search(rf"\b{re.escape(fn_name)}\s*\(", body):
            return "Recursion"
    if re.search(r"\b(?:pickle|open\(|\.txt\b|eof\b|try:|except|ioerror|filenotfounderror|eoferror|exception)\b", combined):
        return "Files & Exceptions"
    return "Arrays, Search & Sort"


def extract_textbook_python_tasks():
    """Extract practical coding TASKs and Exam-style questions from Hodder Chapters 13, 14, 23, 24, 26, 27."""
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
            # Match TASK XX.YY blocks cleanly
            for m in re.finditer(r"(?m)^(TASK\s+\d{2}\.\d{2})\b(.*?)(?=\n(?:TASK\s+\d|WORKED EXAMPLE|\d{2}\.\d{2}\s+[A-Z]|Reflection Point|Summary|Exam-style Questions|$))", txt, re.S):
                tid = m.group(1).strip()
                body = re.sub(r"\n{3,}", "\n\n", m.group(2).strip())
                # Skip tiny header fragments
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
            # Extract Exam-style Questions block at end of chapter
            if "Exam-style Questions" in txt:
                idx = txt.find("Exam-style Questions")
                ebody = txt[idx + len("Exam-style Questions"):].strip()
                # Gather following pages too if exam-style spans to end of PDF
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


SHARED_CSS = r'''
:root {
  --primary: #1e3a8a;
  --accent: #2563eb;
  --success: #059669;
  --warning: #d97706;
  --purple: #6d28d9;
  --bg: #f8fafc;
  --card: #ffffff;
  --text: #0f172a;
  --muted: #475569;
  --border: #cbd5e1;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  overflow-x: clip;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  background: var(--bg); color: var(--text); line-height: 1.62;
}
body { padding: 18px 16px 60px; }
.container { max-width: 1120px; margin: 0 auto; }

.top-nav { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 14px; }
.nav-links { display: flex; flex-wrap: wrap; gap: 8px; }
.nav-pill {
  display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border-radius: 8px;
  text-decoration: none; font-weight: 600; font-size: 12.5px;
  background: #ffffff; color: #1e293b; border: 1px solid var(--border); transition: all 0.15s;
}
.nav-pill:hover { background: #eff6ff; border-color: var(--accent); color: #1d4ed8; }
.nav-pill.primary { background: var(--accent); color: #ffffff; border-color: var(--accent); }
.nav-pill.primary:hover { background: #1d4ed8; }

header.py-hero {
  background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #047857 100%);
  color: #ffffff; padding: 28px; border-radius: 14px; margin-bottom: 20px;
  box-shadow: 0 8px 24px rgba(15,23,42,0.16);
}
header.py-hero h1 { font-size: 25px; font-weight: 800; margin-bottom: 6px; line-height: 1.25; }
.hero-sub { font-size: 14px; color: rgba(255,255,255,0.92); margin-bottom: 12px; }
.hero-stats { display: flex; flex-wrap: wrap; gap: 8px; }
.stat-tag { background: rgba(255,255,255,0.16); color: #ffffff; padding: 4px 11px; border-radius: 6px; font-size: 12.5px; font-weight: 700; }

.toolbar {
  position: sticky; top: 8px; z-index: 90;
  background: rgba(255,255,255,0.96); backdrop-filter: blur(8px);
  border: 1px solid var(--border); border-radius: 12px; padding: 12px 14px;
  margin-bottom: 18px; box-shadow: 0 4px 14px rgba(15,23,42,0.06);
  display: flex; flex-wrap: wrap; gap: 10px; align-items: center; justify-content: space-between;
}
.tb-group { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.tb-select, .tb-input {
  padding: 7px 11px; border: 1px solid var(--border); border-radius: 8px;
  font-size: 13px; color: var(--text); background: #ffffff; font-family: inherit;
}
.tb-input { min-width: 190px; }
.tb-btn {
  padding: 7px 12px; border: 1px solid var(--border); border-radius: 8px;
  background: #ffffff; color: #0f172a; font-size: 12.5px; font-weight: 700; cursor: pointer;
}
.tb-btn:hover { background: #eff6ff; border-color: var(--accent); color: #1d4ed8; }
.tb-btn.export { background: var(--success); color: #ffffff; border-color: var(--success); }
.tb-btn.export:hover { background: #047857; }
.timer-pill {
  font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 13px;
  background: #0f172a; color: #34d399; padding: 6px 12px; border-radius: 8px;
}

.filter-info { font-size: 13px; color: var(--muted); margin-bottom: 12px; font-weight: 600; }

.q-card {
  background: var(--card); border: 1px solid var(--border); border-radius: 12px;
  padding: 20px 22px; margin-bottom: 18px; box-shadow: 0 2px 8px rgba(15,23,42,0.04);
}
.q-head {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
  gap: 8px; padding-bottom: 10px; margin-bottom: 12px; border-bottom: 1px solid #e2e8f0;
}
.q-badges { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.q-num { background: #064e3b; color: #ffffff; padding: 3px 9px; border-radius: 6px; font-size: 12.5px; font-weight: 800; }
.q-src { background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; padding: 3px 9px; border-radius: 6px; font-size: 12px; font-weight: 700; font-family: 'JetBrains Mono', monospace; }
.q-topic { background: #f3e8ff; color: #6d28d9; border: 1px solid #ddd6fe; padding: 3px 9px; border-radius: 6px; font-size: 12px; font-weight: 700; }
.q-marks { background: #fef3c7; color: #92400e; border: 1px solid #fde68a; padding: 3px 9px; border-radius: 6px; font-size: 12px; font-weight: 800; }
.q-file-dl {
  display: inline-flex; align-items: center; gap: 4px; text-decoration: none;
  background: #ecfdf5; color: #065f46; border: 1px solid #10b981;
  padding: 3px 9px; border-radius: 6px; font-size: 11.5px; font-weight: 700;
  font-family: 'JetBrains Mono', monospace; transition: all 0.14s; max-width: 100%;
}
.q-file-dl:hover { background: #d1fae5; border-color: #059669; color: #064e3b; transform: translateY(-1px); }
.q-file-out {
  display: inline-flex; align-items: center; gap: 4px;
  background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1;
  padding: 3px 9px; border-radius: 6px; font-size: 11.5px; font-weight: 600;
  font-family: 'JetBrains Mono', monospace; max-width: 100%;
}
.q-foot-actions { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
.txt-toggle-btn {
  padding: 6px 13px; border-radius: 7px; border: 1px solid #2563eb; background: #eff6ff;
  color: #1e40af; font-weight: 700; font-size: 12.5px; cursor: pointer;
}
.txt-toggle-btn:hover { background: #dbeafe; }
.txt-drawer { display: none; margin-top: 12px; border-top: 2px dashed #bfdbfe; padding-top: 12px; }
.txt-drawer.open { display: block; }
.txt-item { border: 1px solid #bfdbfe; border-radius: 10px; padding: 12px 14px; margin-bottom: 10px; background: #f8fafc; }
.txt-item-head { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 8px; }
.txt-item-meta { font-family: 'JetBrains Mono', monospace; font-size: 12px; font-weight: 700; color: #1e3a8a; }
pre.txt-pre {
  background: #0f172a; color: #e2e8f0; font-family: 'JetBrains Mono', monospace;
  font-size: 12px; line-height: 1.5; padding: 10px 13px; border-radius: 8px;
  overflow-x: auto; margin: 0; white-space: pre; border: 1px solid #334155;
}
.q-pdf-links { display: flex; gap: 6px; flex-wrap: wrap; }
.pdf-link {
  font-size: 12px; font-weight: 700; text-decoration: none; padding: 4px 10px; border-radius: 6px;
  background: #f1f5f9; color: #0f172a; border: 1px solid var(--border);
}
.pdf-link:hover { background: #e2e8f0; }

.q-body p { margin: 5px 0; font-size: 14px; color: #0f172a; }
.q-part { color: #1e3a8a; }
.q-marks-inline { font-family: 'JetBrains Mono', monospace; font-size: 12px; font-weight: 700; color: #b45309; }
pre.q-code, pre.py-ms-code {
  background: #0f172a; color: #f8fafc; font-family: 'JetBrains Mono', monospace;
  font-size: 12.5px; line-height: 1.55; padding: 13px 15px; border-radius: 8px;
  overflow-x: auto; margin: 10px 0; white-space: pre; border: 1px solid #334155;
}
pre.py-ms-code { color: #e2e8f0; border-left: 4px solid #10b981; }

.q-work { margin-top: 12px; }
.editor-label { font-size: 12px; font-weight: 700; color: #065f46; margin-bottom: 4px; display: flex; justify-content: space-between; }
.q-textarea {
  width: 100%; min-height: 130px; padding: 12px 14px; border: 1px solid #334155; border-radius: 8px;
  font-family: 'JetBrains Mono', ui-monospace, monospace; font-size: 12.8px; line-height: 1.5;
  color: #f8fafc; background: #0f172a; resize: vertical; tab-size: 4;
}
.q-textarea:focus { outline: 2px solid #10b981; }

.q-foot { margin-top: 10px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; }
.ms-toggle-btn {
  padding: 6px 13px; border-radius: 7px; border: 1px solid #059669; background: #ecfdf5;
  color: #065f46; font-weight: 700; font-size: 12.5px; cursor: pointer;
}
.ms-toggle-btn:hover { background: #d1fae5; }
.ms-drawer { display: none; margin-top: 12px; border-top: 2px dashed #cbd5e1; padding-top: 12px; }
.ms-drawer.open { display: block; }

.ms-part-box { border: 1px solid #cbd5e1; border-radius: 10px; padding: 14px; margin-bottom: 12px; background: #f8fafc; }
.ms-part-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; font-weight: 800; color: #065f46; font-size: 13.5px; }
.ms-crit { font-size: 13px; color: #1e293b; margin-bottom: 8px; padding-left: 14px; border-left: 3px solid #94a3b8; }

.hub-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 16px; margin-bottom: 22px; }
.hub-card {
  background: #ffffff; border: 1px solid var(--border); border-radius: 12px; padding: 20px;
  text-decoration: none; color: inherit; display: flex; flex-direction: column; gap: 8px;
  box-shadow: 0 2px 8px rgba(15,23,42,0.04); transition: all 0.16s;
}
.hub-card:hover { border-color: #2563eb; transform: translateY(-2px); box-shadow: 0 8px 18px rgba(37,99,235,0.1); }
.hub-card h3 { font-size: 17px; color: #1e3a8a; }
.hub-card p { font-size: 13.5px; color: #475569; flex: 1; }
.hub-cta { font-size: 13px; font-weight: 700; color: #2563eb; }

@media (max-width: 640px) {
  body { padding: 12px 10px 40px; }
  header.py-hero { padding: 18px; }
  header.py-hero h1 { font-size: 20px; }
  .q-card { padding: 15px; }
  .tb-input { min-width: 140px; flex: 1; }
}
'''

PY_INTERACTIVE_JS = r'''
let allMsVisible = false;
let timerSec = 0;
let timerHandle = null;

function formatTime(s) {
  const h = String(Math.floor(s / 3600)).padStart(2, '0');
  const m = String(Math.floor((s % 3600) / 60)).padStart(2, '0');
  const sec = String(s % 60).padStart(2, '0');
  return h + ':' + m + ':' + sec;
}
function toggleTimer(btn) {
  if (timerHandle) { clearInterval(timerHandle); timerHandle = null; btn.textContent = '▶ Tiếp tục'; }
  else {
    timerHandle = setInterval(() => {
      timerSec++;
      document.getElementById('pyTimer').textContent = formatTime(timerSec);
    }, 1000);
    btn.textContent = '⏸ Tạm dừng';
  }
}
function resetTimer() {
  if (timerHandle) { clearInterval(timerHandle); timerHandle = null; }
  timerSec = 0;
  document.getElementById('pyTimer').textContent = '00:00:00';
  const btn = document.getElementById('timerToggleBtn');
  if (btn) btn.textContent = '▶ Bấm giờ';
}
function toggleMs(btn) {
  const card = btn.closest('.q-card');
  const drawer = card.querySelector('.ms-drawer');
  drawer.classList.toggle('open');
  btn.textContent = drawer.classList.contains('open') ? '🙈 Ẩn Python Mark Scheme' : '🐍 Xem Đáp Án & Python Mark Scheme';
}
function toggleTxtDrawer(btn) {
  const card = btn.closest('.q-card');
  const drawer = card.querySelector('.txt-drawer');
  if (!drawer) return;
  drawer.classList.toggle('open');
  const cnt = drawer.getAttribute('data-cnt') || '1';
  btn.textContent = drawer.classList.contains('open') ? '🙈 Ẩn dữ liệu .txt' : `📄 Xem trước dữ liệu .txt (${cnt})`;
}
function toggleAllMs(btn) {
  allMsVisible = !allMsVisible;
  document.querySelectorAll('.ms-drawer').forEach(d => {
    if (allMsVisible) d.classList.add('open'); else d.classList.remove('open');
  });
  document.querySelectorAll('.ms-toggle-btn').forEach(b => {
    b.textContent = allMsVisible ? '🙈 Ẩn Python Mark Scheme' : '🐍 Xem Đáp Án & Python Mark Scheme';
  });
  btn.textContent = allMsVisible ? '🙈 Ẩn toàn bộ Đáp Án' : '🐍 Hiện toàn bộ Python MS';
}
function setupPythonEditors(prefix) {
  document.querySelectorAll('.q-textarea').forEach(ta => {
    const key = prefix + ta.getAttribute('data-qid');
    const saved = localStorage.getItem(key);
    if (saved) ta.value = saved;
    ta.addEventListener('input', () => localStorage.setItem(key, ta.value));
    ta.addEventListener('keydown', e => {
      if (e.key === 'Tab') {
        e.preventDefault();
        const start = ta.selectionStart, end = ta.selectionEnd;
        ta.value = ta.value.substring(0, start) + '    ' + ta.value.substring(end);
        ta.selectionStart = ta.selectionEnd = start + 4;
        localStorage.setItem(key, ta.value);
      }
    });
  });
}
function exportPythonCode(title) {
  const out = [`# ${title}`, `# Exported: ${new Date().toLocaleString()}`, ''];
  let cnt = 0;
  document.querySelectorAll('.q-card').forEach(c => {
    const ta = c.querySelector('.q-textarea');
    const val = ta.value.trim();
    if (val) {
      cnt++;
      out.push(`# === ${ta.getAttribute('data-qid')} ===`);
      out.push(val);
      out.push('');
    }
  });
  if (!cnt) { alert('Bạn chưa viết đoạn code Python nào.'); return; }
  const blob = new Blob([out.join('\n')], {type: 'text/plain;charset=utf-8'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'Cambridge_9618_Python_Practice_Solutions.py';
  a.click();
}
'''


def format_p4_q_body(text: str) -> str:
    text = clean_pdf_text(text)
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s:
            continue
        esc = html_lib.escape(s)
        esc = re.sub(r"^(\([a-z]+\)|\([ivx]+\))", r'<strong class="q-part">\1</strong>', esc)
        esc = re.sub(r"\[(\d{1,2})\]", r'<span class="q-marks-inline">[\1]</span>', esc)
        out.append(f"<p>{esc}</p>")
    return "\n".join(out)


def format_p4_ms_html(parts: list) -> str:
    blocks = []
    for p in parts:
        plbl = html_lib.escape(p["part"])
        mk = html_lib.escape(p["marks"] or "—")
        crit_html = "<br>".join(html_lib.escape(c) for c in p["criteria"] if c)
        crit_box = f'<div class="ms-crit">{crit_html}</div>' if crit_html else ''
        py_code = "\n".join(p["python_code"]).strip()
        py_box = f'<pre class="py-ms-code">{html_lib.escape(py_code)}</pre>' if py_code else '<div style="font-size:12.5px;color:#475569;"><em>(Phần này là ảnh chụp kết quả test / đáp án mô tả — xem MS PDF gốc)</em></div>'
        blocks.append(f'''<div class="ms-part-box">
  <div class="ms-part-head"><span>Part {plbl}</span><span>[{mk} marks]</span></div>
  {crit_box}
  {py_box}
</div>''')
    return "\n".join(blocks)


def build_txt_drawer_html(paper_id: str, txt_files: list, manifest: dict) -> tuple[str, str, int]:
    """Return (top_badge_html, footer_drawer_html, downloadable_count)."""
    if not txt_files:
        return "", "", 0
    badges = []
    preview_items = []
    dl_count = 0
    files_map = manifest.get("files", {})
    out_only = set(manifest.get("output_only", []))

    for fn in txt_files:
        key = f"{paper_id}/{fn}"
        if key in files_map:
            meta = files_map[key]
            href = meta["rel_path"]
            dl_count += 1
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
    return "".join(badges), drawer_html, dl_count


def build_paper4_bank(p4_papers: list, manifest: dict):
    all_qs = []
    for p in p4_papers:
        qs = extract_qp_questions(os.path.join(WORKSPACE, p["qp_pdf"]))
        max_qn = max((q["qnum"] for q in qs), default=5)
        ms_map = extract_p4_ms_with_indent(os.path.join(WORKSPACE, p["ms_pdf"]), max_qn)
        for q in qs:
            parts = ms_map.get(q["qnum"], [])
            py_joined = "\n".join("\n".join(pt["python_code"]) for pt in parts)
            topic = classify_p4_topic(q["text"], py_joined)
            marks = q["marks"]
            if marks == 0 and parts:
                marks = sum(int(x) for pt in parts for x in re.findall(r"\d+", pt["marks"]))
            # Source .txt files specifically mentioned in this question text
            txt_files = sorted(set(re.findall(r"\b[A-Za-z0-9_-]+\.txt\b", q["text"])))
            all_qs.append({
                "paper_id": p["id"],
                "year": p["year"],
                "season_name": p["season_name"],
                "variant": p["variant"],
                "qnum": q["qnum"],
                "start_page": q["start_page"],
                "end_page": q["end_page"],
                "marks": marks,
                "topic": topic,
                "txt_files": txt_files,
                "qp_pdf": p["qp_pdf"],
                "ms_pdf": p["ms_pdf"],
                "text": q["text"],
                "ms_parts": parts,
            })

    all_qs.sort(key=lambda x: (-x["year"], x["paper_id"], x["qnum"]))
    total_q = len(all_qs)
    total_marks = sum(q["marks"] for q in all_qs)
    years = sorted(set(q["year"] for q in all_qs), reverse=True)
    topics = ["OOP", "ADTs", "Recursion", "Files & Exceptions", "Arrays, Search & Sort"]
    topic_counts = {t: sum(1 for q in all_qs if q["topic"] == t) for t in topics}

    year_opts = '<option value="ALL">Tất cả năm (2021–2026)</option>' + "".join(
        f'<option value="{y}">Năm {y}</option>' for y in years
    )
    topic_opts = '<option value="ALL">Tất cả Chủ Đề (87 câu)</option>' + "".join(
        f'<option value="{html_lib.escape(t)}">{html_lib.escape(t)} ({topic_counts[t]})</option>' for t in topics
    )
    var_opts = '<option value="ALL">Tất cả Variants (41/42/43)</option><option value="41">Paper 41</option><option value="42">Paper 42</option><option value="43">Paper 43</option>'

    total_txt_files = len(manifest.get("files", {}))

    cards = []
    for n, q in enumerate(all_qs, 1):
        qid = f"{q['paper_id']}_Q{q['qnum']}"
        qp_href = "../" + url_for_root(q["qp_pdf"]) + f"#page={q['start_page']}"
        ms_href = "../" + url_for_root(q["ms_pdf"])
        file_badges, txt_drawer_html, dl_cnt = build_txt_drawer_html(q["paper_id"], q["txt_files"], manifest)
        txt_btn = (
            f'<button class="txt-toggle-btn" onclick="toggleTxtDrawer(this)">📄 Xem trước dữ liệu .txt ({len(q["txt_files"])})</button>'
            if q["txt_files"] else ""
        )
        cards.append(f'''<article class="q-card" data-year="{q['year']}" data-topic="{html_lib.escape(q['topic'])}" data-var="4{q['variant']}" data-marks="{q['marks']}">
  <div class="q-head">
    <div class="q-badges">
      <span class="q-num">Bài {n}</span>
      <span class="q-src">{html_lib.escape(q['paper_id'])} • Q{q['qnum']} ({q['season_name']} {q['year']} • P4{q['variant']})</span>
      <span class="q-topic">{html_lib.escape(q['topic'])}</span>
      <span class="q-marks">[{q['marks']} marks]</span>
      {file_badges}
    </div>
    <div class="q-pdf-links">
      <a class="pdf-link" href="{qp_href}" target="_blank">📄 QP PDF (p.{q['start_page']})</a>
      <a class="pdf-link" href="{ms_href}" target="_blank">🔑 MS PDF</a>
    </div>
  </div>
  <div class="q-body">
    {format_p4_q_body(q['text'])}
  </div>
  <div class="q-work">
    <div class="editor-label"><span>🐍 Code Python của bạn ({html_lib.escape(qid)} • Tab = 4 spaces • Tự lưu)</span></div>
    <textarea class="q-textarea" data-qid="{html_lib.escape(qid)}" placeholder="# Viết lời giải Python 3 cho {html_lib.escape(qid)} tại đây..."></textarea>
  </div>
  <div class="q-foot">
    <div class="q-foot-actions">
      <button class="ms-toggle-btn" onclick="toggleMs(this)">🐍 Xem Đáp Án &amp; Python Mark Scheme</button>
      {txt_btn}
    </div>
    <span style="font-size:12px;color:#64748b;">Trang QP {q['start_page']}–{q['end_page']} • {q['marks']} marks</span>
  </div>
  {txt_drawer_html}
  <div class="ms-drawer">
    {format_p4_ms_html(q['ms_parts'])}
  </div>
</article>''')

    filter_js = r'''
function filterP4() {
  const yr = document.getElementById('yearFilter').value;
  const tp = document.getElementById('topicFilter').value;
  const vr = document.getElementById('varFilter').value;
  const kw = document.getElementById('kwSearch').value.trim().toLowerCase();
  let shown = 0, mk = 0;
  const cards = document.querySelectorAll('.q-card');
  cards.forEach(c => {
    const okY = (yr === 'ALL' || c.getAttribute('data-year') === yr);
    const okT = (tp === 'ALL' || c.getAttribute('data-topic') === tp);
    const okV = (vr === 'ALL' || c.getAttribute('data-var') === vr);
    const okK = (!kw || c.textContent.toLowerCase().includes(kw));
    if (okY && okT && okV && okK) {
      c.style.display = ''; shown++; mk += parseInt(c.getAttribute('data-marks') || '0', 10);
    } else { c.style.display = 'none'; }
  });
  document.getElementById('visibleStats').textContent = `Đang hiển thị ${shown} / ${cards.length} bài thực hành Python (${mk} marks)`;
}
'''

    html = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cambridge 9618 — Kho Đề Thực Hành Python Paper 4 (2021–2026)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
{KATEX_HEAD}
<style>{SHARED_CSS}</style>
</head>
<body>
<div class="container">
  <div class="top-nav">
    <div class="nav-links">
      <a class="nav-pill" href="../index.html">🏠 Dashboard</a>
      <a class="nav-pill primary" href="index.html">🐍 Python Practical Hub</a>
      <a class="nav-pill" href="textbook_python_tasks.html">📘 Bài Tập Python SGK (Ch 14–27)</a>
      <a class="nav-pill" href="python_cheatsheet.html">⚡ Python Cheatsheet</a>
    </div>
  </div>

  <header class="py-hero">
    <h1>🐍 Kho Đề Thực Hành Code Python Chính Thức — Paper 4 (2021–2026)</h1>
    <div class="hero-sub">Tách riêng toàn bộ 29 đề thi thực hành Cambridge 9618/41–42–43 (2021–2026), trích xuất chuẩn code Python trong Mark Scheme chính thức.</div>
    <div class="hero-stats">
      <span class="stat-tag">29 Đề Paper 4 (2021–2026)</span>
      <span class="stat-tag">{total_q} Câu Thực Hành Python</span>
      <span class="stat-tag">Tổng {total_marks} Marks</span>
      <span class="stat-tag">⬇ {total_txt_files} File .txt Dữ Liệu Tải Về</span>
      <span class="stat-tag">{total_q}/{total_q} Kèm Code Python MS</span>
    </div>
  </header>

  <div class="toolbar">
    <div class="tb-group">
      <select id="topicFilter" class="tb-select" onchange="filterP4()">{topic_opts}</select>
      <select id="yearFilter" class="tb-select" onchange="filterP4()">{year_opts}</select>
      <select id="varFilter" class="tb-select" onchange="filterP4()">{var_opts}</select>
      <input id="kwSearch" class="tb-input" type="text" placeholder="🔍 Tìm tên file .txt, lớp, thuật toán..." oninput="filterP4()">
    </div>
    <div class="tb-group">
      <span id="pyTimer" class="timer-pill">00:00:00</span>
      <button id="timerToggleBtn" class="tb-btn" onclick="toggleTimer(this)">▶ Bấm giờ</button>
      <button class="tb-btn" onclick="resetTimer()">↺</button>
      <button class="tb-btn" onclick="toggleAllMs(this)">🐍 Hiện toàn bộ Python MS</button>
      <button class="tb-btn export" onclick="exportPythonCode('Paper 4 Python Practice (2021-2026)')">📥 Xuất file .py</button>
    </div>
  </div>

  <div class="filter-info" id="visibleStats">Đang hiển thị {total_q} / {total_q} bài thực hành Python ({total_marks} marks)</div>

  {"".join(cards)}
</div>

<script>
{KATEX_SCRIPT}
{PY_INTERACTIVE_JS}
{filter_js}
setupPythonEditors('cs9618_p4py_');
</script>
</body>
</html>
'''
    out_path = os.path.join(PY_DIR, "paper4_practice_bank.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    return {
        "paper_count": len(p4_papers),
        "question_count": total_q,
        "total_marks": total_marks,
        "source_txt_count": total_txt_files,
        "topic_counts": topic_counts,
        "papers": [{"id": p["id"], "year": p["year"], "season": p["season_name"], "variant": p["variant"]} for p in p4_papers],
    }


def build_textbook_python_page(items: list):
    total = len(items)
    chs = sorted(set(it["ch"] for it in items))
    ch_opts = '<option value="ALL">Tất cả chương SGK Python</option>' + "".join(
        f'<option value="{c}">Chapter {c:02d}</option>' for c in chs
    )
    kind_opts = '<option value="ALL">Tất cả (Tasks + Exam-style)</option><option value="TASK">Textbook Programming TASKs</option><option value="EXAM_STYLE">End-of-Chapter Exam Questions</option>'

    cards = []
    for n, it in enumerate(items, 1):
        qid = f"BK_CH{it['ch']:02d}_{it['id'].replace(' ', '_')}"
        pdf_href = "../" + url_for_root(it["pdf_rel"]) + f"#page={it['page']}"
        rev_href = "../" + url_for_root(it["review_href"])
        revs_href = "../" + url_for_root(it["revision_href"])
        body_html = format_p4_q_body(it["body"])
        badge_cls = "q-topic" if it["kind"] == "TASK" else "q-marks"
        kind_lbl = "📘 Programming TASK" if it["kind"] == "TASK" else "📝 End-of-Chapter Exam Qs"
        cards.append(f'''<article class="q-card" data-ch="{it['ch']}" data-kind="{it['kind']}">
  <div class="q-head">
    <div class="q-badges">
      <span class="q-num">#{n}</span>
      <span class="q-src">{html_lib.escape(it['id'])} (Ch {it['ch']:02d} • p.{it['page']})</span>
      <span class="{badge_cls}">{kind_lbl}</span>
    </div>
    <div class="q-pdf-links">
      <a class="pdf-link" href="{pdf_href}" target="_blank">📘 SGK PDF (p.{it['page']})</a>
      <a class="pdf-link" href="{rev_href}" target="_blank">📖 Review</a>
      <a class="pdf-link" href="{revs_href}" target="_blank">🧠 Revision</a>
    </div>
  </div>
  <div class="q-body">
    <div style="font-size:12.5px;color:#475569;font-weight:700;margin-bottom:6px;">{html_lib.escape(it['ch_title'])}</div>
    {body_html}
  </div>
  <div class="q-work">
    <div class="editor-label"><span>🐍 Viết &amp; lưu code Python thử nghiệm ({html_lib.escape(it['id'])})</span></div>
    <textarea class="q-textarea" data-qid="{html_lib.escape(qid)}" placeholder="# Code Python thực hành cho {html_lib.escape(it['id'])}..."></textarea>
  </div>
</article>''')

    filter_js = r'''
function filterBook() {
  const ch = document.getElementById('chFilter').value;
  const kd = document.getElementById('kindFilter').value;
  const kw = document.getElementById('kwSearch').value.trim().toLowerCase();
  let shown = 0;
  const cards = document.querySelectorAll('.q-card');
  cards.forEach(c => {
    const okC = (ch === 'ALL' || c.getAttribute('data-ch') === ch);
    const okK = (kd === 'ALL' || c.getAttribute('data-kind') === kd);
    const okS = (!kw || c.textContent.toLowerCase().includes(kw));
    if (okC && okK && okS) { c.style.display = ''; shown++; }
    else { c.style.display = 'none'; }
  });
  document.getElementById('visibleStats').textContent = `Đang hiển thị ${shown} / ${cards.length} bài thực hành Python theo SGK`;
}
'''

    html = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cambridge 9618 — Bài Tập Thực Hành Code Python Theo Sách Giáo Khoa (Ch 14–27)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
{KATEX_HEAD}
<style>{SHARED_CSS}</style>
</head>
<body>
<div class="container">
  <div class="top-nav">
    <div class="nav-links">
      <a class="nav-pill" href="../index.html">🏠 Dashboard</a>
      <a class="nav-pill primary" href="index.html">🐍 Python Practical Hub</a>
      <a class="nav-pill" href="paper4_practice_bank.html">🏆 Kho Đề Paper 4 (87 Câu)</a>
      <a class="nav-pill" href="python_cheatsheet.html">⚡ Python Cheatsheet</a>
    </div>
  </div>

  <header class="py-hero">
    <h1>📘 Bài Tập Thực Hành Code Python Theo Sách Giáo Khoa Hodder 9618</h1>
    <div class="hero-sub">Tổng hợp toàn bộ Programming TASKs &amp; End-of-Chapter Exam Questions dùng Python trong các chương lập trình trọng tâm (Ch 14, 23, 24, 26, 27).</div>
    <div class="hero-stats">
      <span class="stat-tag">{sum(1 for i in items if i['kind']=='TASK')} Programming TASKs</span>
      <span class="stat-tag">{sum(1 for i in items if i['kind']=='EXAM_STYLE')} Bộ Exam-style SGK</span>
      <span class="stat-tag">Chapters 14, 23, 24, 26, 27</span>
    </div>
  </header>

  <div class="toolbar">
    <div class="tb-group">
      <select id="chFilter" class="tb-select" onchange="filterBook()">{ch_opts}</select>
      <select id="kindFilter" class="tb-select" onchange="filterBook()">{kind_opts}</select>
      <input id="kwSearch" class="tb-input" type="text" placeholder="🔍 Lọc theo từ khóa..." oninput="filterBook()">
    </div>
    <div class="tb-group">
      <button class="tb-btn export" onclick="exportPythonCode('Hodder Textbook Python Tasks')">📥 Xuất file .py</button>
    </div>
  </div>

  <div class="filter-info" id="visibleStats">Đang hiển thị {total} / {total} mục thực hành SGK</div>

  {"".join(cards)}
</div>
<script>
{KATEX_SCRIPT}
{PY_INTERACTIVE_JS}
{filter_js}
setupPythonEditors('cs9618_bkpy_');
</script>
</body>
</html>
'''
    with open(os.path.join(PY_DIR, "textbook_python_tasks.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_python_index(p4_meta: dict, book_count: int):
    tc = p4_meta["topic_counts"]
    html = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cambridge CS 9618 — Trung Tâm Thực Hành Code Python (Full 2021–2026 &amp; SGK)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
<style>{SHARED_CSS}</style>
</head>
<body>
<div class="container">
  <div class="top-nav">
    <div class="nav-links">
      <a class="nav-pill" href="../index.html">🏠 Quay lại Dashboard Chính</a>
      <a class="nav-pill primary" href="paper4_practice_bank.html">🏆 Mở Kho 87 Câu Paper 4</a>
      <a class="nav-pill" href="textbook_python_tasks.html">📘 Bài Tập SGK Python</a>
    </div>
  </div>

  <header class="py-hero">
    <h1>🐍 Trung Tâm Thực Hành Code Python Cambridge 9618 (Paper 4 &amp; SGK)</h1>
    <div class="hero-sub">Tách riêng toàn bộ đề thi thực hành code Python chính thức 2021–2026, bài tập lập trình trong SGK Hodder, 44 file dữ liệu <code style="background:rgba(255,255,255,0.18);padding:1px 6px;border-radius:4px;">.txt</code> tải trực tiếp và bộ code mẫu <code style="background:rgba(255,255,255,0.18);padding:1px 6px;border-radius:4px;">.py</code>.</div>
    <div class="hero-stats">
      <span class="stat-tag">29 Đề Paper 4 (2021–2026)</span>
      <span class="stat-tag">{p4_meta['question_count']} Câu Code Thực Chiến ({p4_meta['total_marks']} Marks)</span>
      <span class="stat-tag">⬇ {p4_meta['source_txt_count']} File .txt Sẵn Dữ Liệu</span>
      <span class="stat-tag">{book_count} Bài Tập SGK (Ch 14–27)</span>
    </div>
  </header>

  <h2 style="font-size:18px;color:#1e3a8a;margin-bottom:12px;">1. Hai Kho Luyện Code Python Chính (Full Coverage)</h2>
  <div class="hub-grid">
    <a class="hub-card" href="paper4_practice_bank.html" style="border-left:5px solid #059669;">
      <div style="display:flex;gap:6px;flex-wrap:wrap;"><span class="q-num">2021–2026</span><span class="q-marks">{p4_meta['question_count']} Câu • {p4_meta['total_marks']} Marks</span></div>
      <h3>🏆 Kho Đề Thi Thực Hành Paper 4 (29 Đề Chính Thức)</h3>
      <p>Gom đủ 100% đề 9618/41–42–43 từ 2021 đến 2026: <strong>OOP ({tc['OOP']})</strong>, <strong>ADTs ({tc['ADTs']})</strong>, <strong>Files &amp; Exceptions ({tc['Files & Exceptions']})</strong>, <strong>Arrays/Sort/Search ({tc['Arrays, Search & Sort']})</strong>, <strong>Recursion ({tc['Recursion']})</strong> — kèm <strong>{p4_meta['source_txt_count']} file .txt có sẵn value bấm tải trực tiếp</strong> và Python Mark Scheme thụt lề chuẩn.</p>
      <span class="hub-cta">Vào làm 87 bài Paper 4 →</span>
    </a>

    <a class="hub-card" href="textbook_python_tasks.html" style="border-left:5px solid #2563eb;">
      <div style="display:flex;gap:6px;flex-wrap:wrap;"><span class="q-src">Hodder Textbook</span><span class="q-topic">{book_count} Bài SGK</span></div>
      <h3>📘 Bài Tập Thực Hành Code Python Theo SGK (Ch 14–27)</h3>
      <p>Toàn bộ 40 Programming TASKs &amp; 5 bộ End-of-Chapter Exam Questions cho Ch 14 (Python Basics), Ch 23 (Algorithms &amp; ADTs), Ch 24 (Recursion), Ch 26 (Binary/Random Files &amp; Exceptions), Ch 27 (OOP).</p>
      <span class="hub-cta">Mở bài tập SGK Python →</span>
    </a>
  </div>

  <h2 style="font-size:18px;color:#1e3a8a;margin-bottom:12px;">2. Cẩm Nang Cú Pháp &amp; Đề Mẫu Có Sẵn File Starter/Solution (.py)</h2>
  <div class="hub-grid">
    <a class="hub-card" href="python_cheatsheet.html">
      <h3>⚡ Python Cheatsheet Trọn Bộ 29 Chapters</h3>
      <p>Tra cứu nhanh mọi cấu trúc Python tương đương Pseudocode Cambridge 9618, Big O, OOP và ADT.</p>
      <span class="hub-cta">Mở Cheatsheet →</span>
    </a>
    <a class="hub-card" href="day_1_exercises.html">
      <h3>🔥 30 Days of Python — Bài Tập Nền Tảng Day 1</h3>
      <p>Chuỗi bài tập khởi động luyện tư duy biến, vòng lặp, danh sách và xử lý chuỗi Python.</p>
      <span class="hub-cta">Mở Day 1 Exercises →</span>
    </a>
    <div class="hub-card">
      <h3>📄 9618/41/O/N/22 Q1 — File &amp; Bubble Sort</h3>
      <p>Đọc <code style="font-family:monospace;">IntegerData.txt</code>, đếm số lần xuất hiện và sắp xếp Bubble Sort chuẩn Paper 4.</p>
      <div class="nav-links" style="margin-top:4px;">
        <a class="pdf-link" href="cambridge_q1_starter.py" download>📥 Starter .py</a>
        <a class="pdf-link" href="cambridge_q1_solution.py" target="_blank">✅ Solution .py</a>
        <a class="pdf-link" href="IntegerData.txt" target="_blank">📄 Data .txt</a>
      </div>
    </div>
    <div class="hub-card">
      <h3>🧬 9618/41/O/N/22 Q2 — OOP Character Class</h3>
      <p>Thiết kế Class Character, phương thức Getter/Setter, đổi tọa độ &amp; vòng lặp kiểm tra hợp lệ.</p>
      <div class="nav-links" style="margin-top:4px;">
        <a class="pdf-link" href="cambridge_q2_starter.py" download>📥 Starter .py</a>
        <a class="pdf-link" href="cambridge_q2_solution.py" target="_blank">✅ Solution .py</a>
      </div>
    </div>
    <div class="hub-card">
      <h3>🛡️ Đề Thực Hành Log Analyzer &amp; Security</h3>
      <p>Bài tập File I/O &amp; Dictionary phân tích <code style="font-family:monospace;">server_logs.txt</code> xuất báo cáo bảo mật.</p>
      <div class="nav-links" style="margin-top:4px;">
        <a class="pdf-link" href="procedural_starter.py" download>📥 Starter .py</a>
        <a class="pdf-link" href="procedural_solution.py" target="_blank">✅ Solution .py</a>
        <a class="pdf-link" href="server_logs.txt" target="_blank">📄 Logs .txt</a>
      </div>
    </div>
    <div class="hub-card">
      <h3>🏗️ OOP Fleet Management Capstone</h3>
      <p>Dự án tổng hợp Encapsulation, Inheritance, <code style="font-family:monospace;">vehicles_input.txt</code> &amp; báo cáo kiểm định.</p>
      <div class="nav-links" style="margin-top:4px;">
        <a class="pdf-link" href="capstone_starter.py" download>📥 Starter .py</a>
        <a class="pdf-link" href="capstone_solution.py" target="_blank">✅ Solution .py</a>
        <a class="pdf-link" href="vehicles_input.txt" target="_blank">📄 Input .txt</a>
      </div>
    </div>
  </div>
</div>
</body>
</html>
'''
    with open(os.path.join(PY_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def main():
    manifest = generate_p4_sources()
    with open(MASTER_JSON, encoding="utf-8") as f:
        papers = json.load(f)
    p4_papers = [p for p in papers if p["paper"] == 4]
    print(f"Processing {len(p4_papers)} Paper 4 papers (2021-2026)...")
    p4_meta = build_paper4_bank(p4_papers, manifest)

    book_items = extract_textbook_python_tasks()
    print(f"Extracted {len(book_items)} Hodder Textbook Python items (TASKs + Exam-style).")
    build_textbook_python_page(book_items)

    build_python_index(p4_meta, len(book_items))

    meta_out = {"paper4": p4_meta, "textbook_count": len(book_items)}
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(meta_out, f, indent=2)

    print("Topic breakdown:", p4_meta["topic_counts"])
    print("Built: python/paper4_practice_bank.html, python/textbook_python_tasks.html, python/index.html")


if __name__ == "__main__":
    main()
