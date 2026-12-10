#!/usr/bin/env python3
"""
Parse all 118 Cambridge CS 9618 official past papers (2021-2026) directly from PDFs
with PyMuPDF, extract Question + Mark Scheme per individual question, classify every
question accurately into Chapters 01-27, save question_bank/json/questions_by_chapter.json,
and generate 27 interactive Light Academic Exam Bank HTML files in exam/by_chapter/.
"""

import argparse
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

from chapters_meta import CHAPTERS, rev_filename, exam_filename
from generate_p4_source_files import generate_all as generate_p4_sources
from build_python_practice_hub import (
    extract_p4_ms_with_indent,
    classify_p4_topic,
    extract_textbook_python_tasks,
    build_txt_drawer_html,
    format_p4_ms_html,
    build_unified_skill_shell,
)

MASTER_JSON = os.path.join(WORKSPACE, "question_bank", "json", "question_bank_master.json")
OUT_JSON = os.path.join(WORKSPACE, "question_bank", "json", "questions_by_chapter.json")
SKILL_JS = os.path.join(WORKSPACE, "question_bank", "skill_bank_data.js")
SKILL_META_JSON = os.path.join(WORKSPACE, "question_bank", "json", "python_practice_index.json")
OUT_DIR = os.path.join(WORKSPACE, "exam", "by_chapter")
os.makedirs(OUT_DIR, exist_ok=True)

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
      throwOnError: false
    });
  }
}'''

# Weighted regex rules for high-precision syllabus classification: list of (pattern, weight)
CLASSIFIER_RULES = {
    1: [
        (r"\b(?:two'?s complement|denary|hexadecimal|binary|bcd|binary coded decimal|sign(?:ed)? integer)\b", 3),
        (r"\b(?:kibibyte|mebibyte|gibibyte|tebibyte|kib|mib|gib|kilobyte|megabyte)\b", 4),
        (r"\b(?:bitmap|vector graphic|pixel|colour depth|bit depth|image resolution|drawing list)\b", 4),
        (r"\b(?:sampling rate|sampling resolution|sound file|analogue|quantis|nyquist|bit rate)\b", 4),
        (r"\b(?:run-length encoding|rle|lossy|lossless compression|ascii|unicode)\b", 4),
    ],
    2: [
        (r"\b(?:star topology|bus topology|mesh topology|client-server|peer-to-peer|lan\b|wan\b)\b", 4),
        (r"\b(?:csma/cd|collision|jam signal|carrier sense|ethernet|hub|switch|router|wap|nic|repeater|bridge)\b", 4),
        (r"\b(?:fibre optic|copper cable|twisted pair|coaxial|wireless|radio wave|microwave|cloud computing)\b", 4),
        (r"\b(?:ipv4|ipv6|ip address|subnet|dns|domain name|url|mac address|static ip|dynamic ip|public ip|private ip)\b", 4),
        (r"\b(?:world wide web|web browser|html|server|bit streaming|real-time|on-demand|buffering)\b", 3),
    ],
    3: [
        (r"\b(?:embedded system|microprocessor|monitoring system|control system|actuator|feedback)\b", 4),
        (r"\b(?:sensor|infra-red|pressure sensor|temperature sensor|acoustic|light sensor|moisture)\b", 4),
        (r"\b(?:sram|dram|static ram|dynamic ram|refresh|capacitors|flip-flops)\b", 5),
        (r"\b(?:rom\b|prom\b|eprom|eeprom|primary memory|secondary storage)\b", 4),
        (r"\b(?:magnetic hard disk|hdd|platter|read-write head|ssd|solid state|nand|nor flash|floating gate|control gate)\b", 5),
        (r"\b(?:optical disc|cd\b|dvd\b|blu-ray|laser|pit|land|virtual memory|touchscreen|capacitive|resistive|printer|3d printer|speaker|microphone)\b", 4),
    ],
    4: [
        (r"\b(?:logic circuit|logic gate|logic expression|truth table|logic statement)\b", 6),
        (r"\b(?:nand|nor|xor|xnor|not gate|and gate|or gate)\b", 3),
        (r"NOT\s*\(|AND\s*\(|OR\s+B\b|XOR", 2),
    ],
    5: [
        (r"\b(?:von neumann|stored program)\b", 5),
        (r"\b(?:pc\b|mar\b|mdr\b|cir\b|acc\b|ix\b|sr\b|program counter|memory address register|memory data register|current instruction register|status register|index register|accumulator)\b", 4),
        (r"\b(?:fetch-execute|fetch execute|register transfer|rtn|cu\b|control unit|alu\b|arithmetic logic unit|system clock)\b", 4),
        (r"\b(?:address bus|data bus|control bus|bidirectional|unidirectional|bus width|clock speed|number of cores|cache memory)\b", 4),
        (r"\b(?:interrupt|isr\b|interrupt service routine|priority)\b", 4),
        (r"\b(?:usb\b|hdmi\b|vga\b|port\b)\b", 3),
    ],
    6: [
        (r"\b(?:assembly language|assembler|two-pass|symbol table|forward reference|machine code)\b", 5),
        (r"\b(?:immediate addressing|direct addressing|indirect addressing|indexed addressing|relative addressing)\b", 6),
        (r"\b(?:ldm|ldd|ldi|ldx|ldr|sto|inc\b|dec\b|jmp|jpe|jpn|cmp|cmi|out|in\b|end\b|lsl|lsr|and #|or #|xor #)\b", 4),
        (r"\b(?:trace table.*accumulator|accumulator.*acc|instruction group|opcode|operand)\b", 3),
    ],
    7: [
        (r"\b(?:operating system|\bos\b|memory management|file management|device driver|user interface|process management)\b", 4),
        (r"\b(?:utility software|defragment|disk formatter|disk repair|virus checker|backup software|compression software)\b", 5),
        (r"\b(?:program library|dll\b|dynamic link library)\b", 6),
        (r"\b(?:compiler|interpreter|assembler|ide\b|integrated development|prettyprinting|breakpoints|single stepping|context-sensitive|translator)\b", 4),
    ],
    8: [
        (r"\b(?:data security|data integrity|data privacy|authentication|biometric|password|user id)\b", 4),
        (r"\b(?:malware|virus|worm|spyware|trojan|pharming|phishing|ransomware|firewall|proxy server)\b", 5),
        (r"\b(?:parity check|parity bit|parity block|checksum|check digit|echo check|arq|automatic repeat)\b", 6),
        (r"\b(?:validation|verification|range check|type check|length check|presence check|format check|double entry|visual check)\b", 5),
    ],
    9: [
        (r"\b(?:ethic|ethics|acm|ieee|bcs|code of conduct|professional body)\b", 6),
        (r"\b(?:copyright|ownership|intellectual property|plagiarism|software piracy)\b", 5),
        (r"\b(?:commercial licence|open source|shareware|freeware|licence|license)\b", 6),
        (r"\b(?:artificial intelligence.*society|ethical|legal|privacy implication)\b", 4),
    ],
    10: [
        (r"\b(?:relational database|database|table|attribute|tuple|entity|relationship|er diagram|entity-relationship|erd)\b", 4),
        (r"\b(?:primary key|foreign key|candidate key|secondary key|composite key|referential integrity)\b", 4),
        (r"\b(?:1nf|2nf|3nf|normalis|normal form|partial dependency|transitive dependency|repeating group|data redundancy)\b", 6),
        (r"\b(?:data dictionary|dbms|database management|sql\b|ddl\b|dml\b|select\b|from\b|where\b|create table|insert into|alter table|inner join|group by|order by|sum\(|count\()\b", 4),
    ],
    11: [
        (r"\b(?:abstraction|decomposition|computational thinking|pattern recognition)\b", 6),
        (r"\b(?:flowchart|structured english|identifier table|algorithm design)\b", 4),
        (r"\b(?:write an algorithm|pseudocode.*input|pseudocode.*output|validation.*input)\b", 2),
    ],
    12: [
        (r"\b(?:structure chart|open circle|solid circle|diamond|loop arc|selection)\b", 6),
        (r"\b(?:subroutine|procedure|function|byval|byref|parameter|passed by reference|passed by value|local variable|global variable)\b", 5),
        (r"\b(?:stepwise refinement|modular|trace table|dry run|dry-run)\b", 5),
    ],
    13: [
        (r"\b(?:1d array|2d array|two-dimensional array|one-dimensional array|array)\b", 3),
        (r"\b(?:record\b|user-defined|type\s+\w+|endtype)\b", 5),
        (r"\b(?:text file|openfile|readfile|writefile|closefile|eof\()\b", 5),
        (r"\b(?:stack\b|queue\b|linked list|abstract data type|adt\b|lifo|fifo|null pointer|free list|enqueue|dequeue|push|pop)\b", 5),
    ],
    14: [
        (r"\b(?:left\(|right\(|mid\(|length\(|to_upper|to_lower|lcase|ucase|num_to_str|str_to_num|asc\(|chr\()\b", 5),
        (r"\b(?:div\b|mod\b|substring|string manipulation|concatenat|character)\b", 4),
        (r"\b(?:for\s+\.\.\.\s+to|repeat\s*\.\.\.\s*until|while\s*\.\.\.\s*do|case\s+of|endcase|endwhile)\b", 3),
    ],
    15: [
        (r"\b(?:pdlc|program development life cycle|waterfall|iterative|rad\b|rapid application)\b", 6),
        (r"\b(?:white-box|black-box|stub testing|walkthrough|integration testing|alpha testing|beta testing|acceptance testing)\b", 6),
        (r"\b(?:test data|normal data|abnormal data|extreme data|boundary data|dry-run testing)\b", 5),
        (r"\b(?:syntax error|logic error|run-time error|runtime error|maintenance|corrective|adaptive|perfective)\b", 5),
    ],
    16: [
        (r"\b(?:floating-point|floating point|mantissa|exponent|normalis|underflow|overflow)\b", 6),
        (r"\b(?:enumerated|pointer type|set type|composite data type|non-composite)\b", 5),
        (r"\b(?:serial file|sequential file|random file|direct access|hashing algorithm.*file)\b", 4),
    ],
    17: [
        (r"\b(?:circuit switching|packet switching)\b", 6),
        (r"\b(?:tcp/ip|application layer|transport layer|internet layer|link layer|encapsulation)\b", 6),
        (r"\b(?:http|https|ftp|smtp|pop3|imap|bittorrent|tracker|swarm|seeder|leecher|peer-to-peer|star network)\b", 5),
    ],
    18: [
        (r"\b(?:risc\b|cisc\b|reduced instruction|complex instruction|load-store)\b", 6),
        (r"\b(?:pipelining|pipeline|hazard|data hazard|control hazard|structural hazard|operand forwarding|stall|flush)\b", 6),
        (r"\b(?:flynn|sisd|simd|misd|mimd|parallel processing|massively parallel)\b", 6),
        (r"\b(?:virtual machine|guest os|host os|hypervisor|emulat)\b", 5),
    ],
    19: [
        (r"\b(?:half adder|full adder|half-adder|full-adder|carry\s+out|sum\b)\b", 6),
        (r"\b(?:flip-flop|sr flip|jk flip|latch|clock pulse|bistable|invalid state)\b", 6),
        (r"\b(?:karnaugh|k-map|de morgan|boolean algebra|sum-of-products|sum of products|absorptive|distributive|complement)\b", 6),
    ],
    20: [
        (r"\b(?:paging|page frame|segmentation|thrashing|virtual memory.*page|page table)\b", 6),
        (r"\b(?:process state|ready state|running state|blocked state|pcb\b|process control block|scheduling|round robin|sjf|shortest job)\b", 6),
        (r"\b(?:lexical analysis|syntax analysis|code generation|optimisation|symbol table|token|bnf|backus-naur|syntax diagram)\b", 6),
        (r"\b(?:reverse polish|rpn\b|infix|postfix|evaluation.*stack)\b", 6),
    ],
    21: [
        (r"\b(?:symmetric key|asymmetric key|public key|private key|session key)\b", 6),
        (r"\b(?:digital signature|hash|message digest|digital certificate|ca\b|certificate authority|pki\b)\b", 6),
        (r"\b(?:ssl\b|tls\b|handshake|record protocol|plain text|cipher text)\b", 5),
        (r"\b(?:quantum cryptography|qkd\b|photon|polaris|eavesdrop)\b", 6),
    ],
    22: [
        (r"\b(?:dijkstra|a\*|heuristic|admissible|shortest path|weighted graph)\b", 6),
        (r"\b(?:machine learning|supervised|unsupervised|reinforcement learning|clustering|labelled data|reward)\b", 6),
        (r"\b(?:artificial neural|neural network|ann\b|deep learning|backpropagation|hidden layer|weight|bias|node)\b", 6),
    ],
    23: [
        (r"\b(?:binary search|linear search|bubble sort|insertion sort)\b", 6),
        (r"\b(?:linked list|binary tree|binary search tree|bst\b|pre-order|in-order|post-order|root pointer|free list|hash table|collision)\b", 5),
        (r"\b(?:big o|time complexity|space complexity|o\(1\)|o\(log n\)|o\(n\)|o\(n\^2\)|o\(2\^n\)|graph.*edge|adjacency)\b", 6),
        (r"\b(?:stack|queue|circular queue|enqueue|dequeue|push|pop|head|tail)\b", 4),
    ],
    24: [
        (r"\b(?:recursion|recursive|base case|general case|winding|unwinding|call stack|stack frame|tail recursion)\b", 7),
        (r"\b(?:trace.*recursive|recursive function|recursive procedure)\b", 6),
    ],
    25: [
        (r"\b(?:programming paradigm|imperative|procedural paradigm|low-level paradigm)\b", 7),
        (r"\b(?:low-level programming|high-level.*paradigm|imperative.*declarative)\b", 6),
    ],
    26: [
        (r"\b(?:exception|try\b|except\b|catch\b|finally\b|raise|eoferror|filenotfounderror|ioerror|runtime error handling)\b", 7),
        (r"\b(?:random file|random-access|seek|getrecord|putrecord|pickle|serial file|sequential file|openfile|readfile|writefile)\b", 6),
        (r"\b(?:file.*open|file.*read|file.*close|\.txt)\b", 4),
    ],
    27: [
        (r"\b(?:object-oriented|oop\b|encapsulation|inheritance|polymorphism|containment|aggregation)\b", 7),
        (r"\b(?:constructor|__init__|getter|setter|method|superclass|subclass|derived class|base class|overrid|uml class diagram|private attribute|public method|abstract class|garbage collection)\b", 6),
        (r"\b(?:declare a class|class \w+)\b", 5),
    ],
    28: [
        (r"\b(?:assembly language|assembler|ldm\b|ldd\b|ldi\b|ldx\b|sto\b|cmi\b|jpe\b|jpn\b|lsl\b|lsr\b|accumulator)\b", 7),
        (r"\b(?:indirect addressing|indexed addressing|relative addressing|symbolic address|bitmask|masking)\b", 6),
    ],
    29: [
        (r"declarative programming language is used", 15),
        (r"\b(?:prolog|knowledge base|predicate|arity|instantiat|backtracking|anonymous variable|capitalOf)\b", 7),
        (r"(?:^|\n)01\s+[a-z]+\(", 10),
        (r"\b(?:clause|fact.*rule|query|goal)\b", 4),
    ],
}

PAPER_CANDIDATE_CHAPTERS = {
    1: list(range(1, 11)),
    2: list(range(11, 16)),
    3: list(range(16, 30)),
    4: [23, 24, 26, 27],
}

# Sensible fallbacks if keyword score is tied at 0
PAPER_DEFAULT_CH = {1: 3, 2: 14, 3: 18, 4: 23}


def url_for_root(rel_path: str) -> str:
    nfc = unicodedata.normalize("NFC", rel_path)
    return "/".join(urllib.parse.quote(seg) for seg in nfc.split("/"))


def extract_qp_questions(qp_path: str):
    """Extract all numbered questions from a Cambridge 9618 QP PDF using left-margin coordinates."""
    doc = pymupdf.open(qp_path)
    starts = []
    for pno in range(1, len(doc)):
        page = doc[pno]
        for b in page.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for line in b["lines"]:
                txt = "".join(sp["text"] for sp in line["spans"]).strip()
                x0, y0 = line["bbox"][0], line["bbox"][1]
                m = re.match(r"^(\d{1,2})(?:\s|$)", txt)
                if not m:
                    continue
                sp = line["spans"][0]
                if 40 <= x0 <= 62 and 55 <= y0 <= 780 and sp["size"] >= 9.5:
                    starts.append((int(m.group(1)), pno, round(y0, 2)))

    # Enforce monotonic 1, 2, 3...
    ordered = []
    expected = 1
    for s in starts:
        if s[0] == expected:
            ordered.append(s)
            expected += 1

    questions = []
    for idx, (qnum, spage, sy) in enumerate(ordered):
        if idx + 1 < len(ordered):
            _, epage, ey = ordered[idx + 1]
        else:
            epage, ey = len(doc) - 1, 9999.0

        lines_out = []
        has_diagram = False
        for pno in range(spage, epage + 1):
            page = doc[pno]
            if len(page.get_images()) > 0 or len(page.get_drawings()) > 25:
                has_diagram = True
            page_lines = []
            for b in page.get_text("dict")["blocks"]:
                if b["type"] != 0:
                    continue
                for line in b["lines"]:
                    txt = "".join(sp["text"] for sp in line["spans"]).rstrip()
                    if not txt.strip():
                        continue
                    x0, y0 = line["bbox"][0], line["bbox"][1]
                    if pno == spage and y0 < sy - 2:
                        continue
                    if pno == epage and y0 >= ey - 2:
                        continue
                    st = clean_pdf_text(txt.strip())
                    if not st:
                        continue
                    if y0 < 52 or y0 > 798:
                        continue
                    if re.match(r"^(?:©\s*(?:UCLES|Cambridge)|9618/\d{2}|\[Turn over|BLANK PAGE)", st, re.I):
                        continue
                    if re.match(r"^[\u0100-\u024f\u00ae\u00b4\u00ed\u00f5\u00ef\u00c5\u00d7\u00fe\u00b8\u00b5\s]+$", st) or "Ĭ" in st:
                        continue
                    if re.match(r"^\d{1,2}$", st) and y0 > 750:
                        continue
                    if re.match(r"^[\.\s…]+$", st) or re.match(r"^[,;\s]+$", st):
                        continue
                    # Preserve relative indentation for code/pseudocode or bullet lines
                    indent = ""
                    if x0 > 95:
                        indent = "  " * min(6, int((x0 - 80) / 14))
                    clean_st = re.sub(r"\.{5,}", " ______ ", st)
                    page_lines.append((round(y0, 1), round(x0, 1), indent + clean_st))
            page_lines.sort()
            # Truncate cleanly at any copyright footer block ("Permission to reproduce..." / "To avoid the issue of disclosure...")
            trunc_idx = None
            for li, (_, _, content) in enumerate(page_lines):
                low = content.lower()
                if any(k in low for k in (
                    "permission to reproduce", "to avoid the issue of disclosure",
                    "reasonable effort has been made", "cambridge assessment international",
                    "cambridge international education is the name", "local examinations syndicate"
                )):
                    trunc_idx = li
                    break
            if trunc_idx is not None:
                page_lines = page_lines[:trunc_idx]
            # Merge lines sharing the exact same y coordinate if separated horizontally (e.g. "A  |  B" or "1.  text")
            merged_y = []
            for y0, x0, content in page_lines:
                if merged_y and abs(merged_y[-1][0] - y0) < 2.5 and x0 > merged_y[-1][1] + 20:
                    merged_y[-1] = (y0, x0, merged_y[-1][2] + "   " + content.strip())
                else:
                    merged_y.append((y0, x0, content))
            for _, _, content in merged_y:
                lines_out.append(content)

        # Strip leading standalone question number "1" on first line
        if lines_out and re.match(rf"^{qnum}$", lines_out[0].strip()):
            lines_out = lines_out[1:]
        elif lines_out and re.match(rf"^{qnum}\s+", lines_out[0].strip()):
            lines_out[0] = re.sub(rf"^{qnum}\s+", "", lines_out[0].strip(), count=1)

        text = "\n".join(lines_out).strip()
        marks = sum(int(m) for m in re.findall(r"\[(\d{1,2})\]", text) if 1 <= int(m) <= 20)
        if re.search(r"\b(?:truth table|logic circuit|karnaugh|k-map|diagram|flowchart|structure chart|binary tree|linked list|draw\b|shade|complete the table)\b", text, re.I):
            has_diagram = True

        questions.append({
            "qnum": qnum,
            "start_page": spage + 1,  # 1-based for PDF #page= anchor
            "end_page": epage + 1,
            "marks": marks,
            "has_diagram": has_diagram,
            "text": text,
        })
    return questions


def extract_ms_questions(ms_path: str, max_qnum: int):
    """
    Extract structured Mark Scheme entries {qnum: [{"part": "1(a)", "answer": "...", "marks": "2"}, ...]}
    using visual coordinates via page.rotation_matrix so both Portrait (rot=0) and Landscape (rot=90) work.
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
        q_x, a_x, m_x, top_hdr_y = None, None, None, 9999.0

        for b in page.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for line in b["lines"]:
                txt = "".join(sp["text"] for sp in line["spans"]).rstrip()
                st = txt.strip()
                if not st:
                    continue
                r = pymupdf.Rect(line["bbox"]) * mat
                x0, y0 = round(r.x0, 1), round(r.y0, 1)
                if st == "Question" and x0 < 150:
                    q_x = x0 if q_x is None else min(q_x, x0)
                    if y0 < 120:
                        top_hdr_y = min(top_hdr_y, y0)
                elif st == "Answer" and 120 < x0 < 600:
                    a_x = x0 if a_x is None else min(a_x, x0)
                elif st == "Marks" and x0 > 400:
                    m_x = x0 if m_x is None else max(m_x, x0)
                vis_lines.append((y0, x0, st))

        if q_x is None:
            q_x = 56.0
        if m_x is None:
            m_x = page.rect.width - 95.0
        if top_hdr_y == 9999.0:
            top_hdr_y = 55.0
        bottom_limit = page.rect.height - 32.0

        vis_lines.sort()
        for y0, x0, st in vis_lines:
            if y0 <= top_hdr_y + 3 or y0 >= bottom_limit:
                continue
            if st in ("Question", "Answer", "Marks", "PUBLISHED", "BLANK PAGE"):
                continue
            if re.match(r"^(?:©\s*(?:UCLES|Cambridge)|Page \d+ of \d+|9618/\d{2}|May/June|October/November|February/March)", st):
                continue

            # Leftmost Question column sits cleanly within [q_x - 5, q_x + 42], well left of Answer text (q_x + 55+)
            if x0 < q_x + 42:
                m_part = re.match(r"^(\d{1,2})((?:\([a-z]+\)|\([ivx]+\))+)$", st)
                m_solo = re.match(r"^(\d{1,2})()$", st) if x0 >= q_x - 5 else None
                m_q = m_part or m_solo
                if m_q:
                    qn = int(m_q.group(1))
                    is_valid_seq = (1 <= qn <= max_qnum) and (cur_q is None or (cur_q <= qn <= cur_q + 3))
                    if is_valid_seq:
                        cur_q = qn
                        cur_part = {"part": st, "lines": [], "marks": ""}
                        entries_by_q.setdefault(cur_q, []).append(cur_part)
                        continue
            # Answer / Marks columns
            if cur_part is not None:
                if x0 >= m_x - 20 and re.match(r"^\d{1,2}$", st):
                    if not cur_part["marks"]:
                        cur_part["marks"] = st
                    else:
                        cur_part["marks"] += f"+{st}"
                else:
                    cur_part["lines"].append(st)

    return entries_by_q


def classify_question(paper: int, text: str, ms_entries: list) -> int:
    """Assign question to its best matching Chapter (1..27) constrained by Paper."""
    ms_text = " ".join(" ".join(p["lines"]) for p in ms_entries)
    combined = (text + "\n" + ms_text).lower()

    candidates = PAPER_CANDIDATE_CHAPTERS[paper]
    best_ch = PAPER_DEFAULT_CH[paper]
    best_score = -1

    for ch_num in candidates:
        score = 0
        for pat, w in CLASSIFIER_RULES[ch_num]:
            matches = re.findall(pat, combined, re.I)
            if matches:
                # Cap repeated occurrences of the same keyword per pattern at 4 to avoid code identifier skew
                score += w * min(4, len(matches))
        if score > best_score:
            best_score = score
            best_ch = ch_num

    # Special Paper 4 tie-breaker/refinement:
    # Paper 4 Qs with CLASS + inheritance/constructor/methods belong to Ch 27;
    # Paper 4 Qs primarily about Open/Read/Pickle/Try-Except go to Ch 26 if Ch 27 isn't dominant;
    # Paper 4 Qs with Recursive function go to Ch 24; Search/Sort/Stack/Queue/LinkedList/BST go to Ch 23.
    if paper == 4 and best_score <= 0:
        best_ch = 23

    return best_ch


def clean_pdf_text(s: str) -> str:
    """Strip PDF control chars and normalize private-use bullet glyphs."""
    s = s.replace("\uf0b7", "•").replace("\uf0a7", "•").replace("\uf02d", "-")
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", s)


def format_q_text_html(text: str) -> str:
    """Render raw QP question text neatly into clean HTML preserving sub-parts and pseudocode."""
    text = clean_pdf_text(text)
    lines = text.splitlines()
    out = []
    in_code = False

    def is_code_line(ln: str) -> bool:
        s = ln.strip()
        if re.match(r"^(?:DECLARE|CONSTANT|TYPE|ENDTYPE|CLASS|ENDCLASS|PUBLIC|PRIVATE|PROCEDURE|ENDPROCEDURE|FUNCTION|ENDFUNCTION|IF\s+.*\s+THEN|ENDIF|ELSE|FOR\s+.*\s+TO|NEXT\s+|WHILE\s+|ENDWHILE|REPEAT|UNTIL|CASE\s+OF|ENDCASE|OPENFILE|READFILE|WRITEFILE|CLOSEFILE|CALL\s+|RETURN\s+|OUTPUT\s+|INPUT\s+|TRY|EXCEPT|CATCH|FINALLY|def\s+|class\s+|for\s+|while\s+|if\s+|import\s+)", s):
            return True
        if "←" in s or "<--" in s or ln.startswith("    "):
            return True
        return False

    for ln in lines:
        s = ln.strip()
        if not s:
            if in_code:
                out.append("</pre>")
                in_code = False
            continue
        if is_code_line(ln):
            if not in_code:
                out.append('<pre class="q-code">')
                in_code = True
            out.append(html_lib.escape(ln))
        else:
            if in_code:
                out.append("</pre>")
                in_code = False
            esc = html_lib.escape(s)
            # Bold part markers like (a), (b)(i), [3]
            esc = re.sub(r"^(\([a-z]+\)|\([ivx]+\))", r'<strong class="q-part">\1</strong>', esc)
            esc = re.sub(r"\[(\d{1,2})\]", r'<span class="q-marks-inline">[\1]</span>', esc)
            out.append(f"<p>{esc}</p>")
    if in_code:
        out.append("</pre>")
    return "\n".join(out)


def format_ms_html(ms_entries: list) -> str:
    if not ms_entries:
        return '<div class="ms-empty">Mark Scheme cho câu này xem trực tiếp trong file MS PDF chính thức ở nút góc trên.</div>'
    rows = []
    for part in ms_entries:
        p_lbl = html_lib.escape(clean_pdf_text(part["part"]))
        ans_lines = "<br>".join(html_lib.escape(clean_pdf_text(l)) for l in part["lines"]) if part["lines"] else "<em>Xem MS PDF gốc</em>"
        mk = html_lib.escape(clean_pdf_text(part["marks"]) or "—")
        rows.append(f'<tr><td class="ms-part">{p_lbl}</td><td class="ms-ans">{ans_lines}</td><td class="ms-mk">{mk}</td></tr>')
    return '<div class="table-scroll"><table class="ms-table"><thead><tr><th style="width:90px;">Part</th><th>Cambridge Official Mark Scheme</th><th style="width:70px;">Marks</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table></div>"


EXAM_JS = r'''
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
  if (timerHandle) {
    clearInterval(timerHandle);
    timerHandle = null;
    btn.textContent = '▶ Tiếp tục';
  } else {
    timerHandle = setInterval(() => {
      timerSec++;
      document.getElementById('examTimer').textContent = formatTime(timerSec);
    }, 1000);
    btn.textContent = '⏸ Tạm dừng';
  }
}
function resetTimer() {
  if (timerHandle) { clearInterval(timerHandle); timerHandle = null; }
  timerSec = 0;
  document.getElementById('examTimer').textContent = '00:00:00';
  const btn = document.getElementById('timerToggleBtn');
  if (btn) btn.textContent = '▶ Bấm giờ';
}

function toggleMs(btn) {
  const card = btn.closest('.q-card');
  const drawer = card.querySelector('.ms-drawer');
  drawer.classList.toggle('open');
  btn.textContent = drawer.classList.contains('open') ? '🙈 Ẩn Mark Scheme' : '👁️ Xem Mark Scheme chính thức';
}
function toggleTxtDrawer(btn) {
  const drawer = btn.closest('.q-card').querySelector('.txt-drawer');
  if (!drawer) return;
  drawer.classList.toggle('open');
  const cnt = drawer.getAttribute('data-cnt') || '1';
  btn.textContent = drawer.classList.contains('open') ? '🙈 Ẩn dữ liệu .txt' : `📄 Xem trước dữ liệu .txt (${cnt})`;
}

function toggleAllMs(btn) {
  allMsVisible = !allMsVisible;
  document.querySelectorAll('.q-drawer-wrap').forEach(() => {});
  document.querySelectorAll('.ms-drawer').forEach(d => {
    if (allMsVisible) d.classList.add('open');
    else d.classList.remove('open');
  });
  document.querySelectorAll('.ms-toggle-btn').forEach(b => {
    b.textContent = allMsVisible ? '🙈 Ẩn Mark Scheme' : '👁️ Xem Mark Scheme chính thức';
  });
  btn.textContent = allMsVisible ? '🙈 Ẩn toàn bộ Mark Scheme' : '👁️ Hiện toàn bộ Mark Scheme';
}

function filterQuestions() {
  const yr = document.getElementById('yearFilter').value;
  const pp = document.getElementById('paperFilter').value;
  const kw = document.getElementById('kwSearch').value.trim().toLowerCase();
  let shown = 0, totalShownMarks = 0;
  const cards = document.querySelectorAll('.q-card');
  cards.forEach(c => {
    const cy = c.getAttribute('data-year');
    const cp = c.getAttribute('data-paper');
    const txt = c.textContent.toLowerCase();
    const okY = (yr === 'ALL' || cy === yr);
    const okP = (pp === 'ALL' || cp === pp);
    const okK = (!kw || txt.includes(kw));
    if (okY && okP && okK) {
      c.style.display = '';
      shown++;
      totalShownMarks += parseInt(c.getAttribute('data-marks') || '0', 10);
    } else {
      c.style.display = 'none';
    }
  });
  document.getElementById('visibleStats').textContent = `Đang hiển thị ${shown} / ${cards.length} câu hỏi (${totalShownMarks} marks)`;
}

function setupAutosave(chNum) {
  document.querySelectorAll('.q-textarea').forEach(ta => {
    const key = `cs9618_ch${chNum}_` + ta.getAttribute('data-qid');
    const saved = localStorage.getItem(key);
    if (saved) ta.value = saved;
    ta.addEventListener('input', () => {
      localStorage.setItem(key, ta.value);
    });
  });
}

function exportSubmission(chNum, chTitle) {
  const lines = [
    `CAMBRIDGE 9618 — CHAPTER ${String(chNum).padStart(2, '0')} EXAM SUBMISSION`,
    `Topic: ${chTitle}`,
    `Elapsed Time: ${document.getElementById('examTimer').textContent}`,
    `Exported: ${new Date().toLocaleString()}`,
    '='.repeat(68),
    ''
  ];
  let answered = 0;
  document.querySelectorAll('.q-card').forEach(c => {
    const qid = c.querySelector('.q-textarea').getAttribute('data-qid');
    const val = c.querySelector('.q-textarea').value.trim();
    const mk = c.getAttribute('data-marks');
    if (val) {
      answered++;
      lines.push(`[${qid}] (${mk} marks)`);
      lines.push(val);
      lines.push('-'.repeat(40));
    }
  });
  if (answered === 0) {
    alert('Bạn chưa nhập câu trả lời nào trong trang này.');
    return;
  }
  const blob = new Blob([lines.join('\n')], {type: 'text/plain;charset=utf-8'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `Cambridge_9618_Chapter${String(chNum).padStart(2, '0')}_Submission.txt`;
  a.click();
}
'''


def paper_gradient(paper: str) -> str:
    return {
        "P1": "linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%)",
        "P2": "linear-gradient(135deg, #0f766e 0%, #0284c7 100%)",
        "P3": "linear-gradient(135deg, #312e81 0%, #6d28d9 100%)",
        "P4": "linear-gradient(135deg, #1e1b4b 0%, #4338ca 100%)",
    }[paper]


def build_exam_html(idx: int, q_list: list, txt_manifest: dict):
    ch = CHAPTERS[idx]
    cnum = ch["num"]
    total_q = len(q_list)
    total_marks = sum(q["marks"] for q in q_list)
    years = sorted(set(q["year"] for q in q_list), reverse=True)
    papers_present = sorted(set(q["paper"] for q in q_list))

    prev_ch = CHAPTERS[idx - 1] if idx > 0 else None
    next_ch = CHAPTERS[idx + 1] if idx + 1 < len(CHAPTERS) else None
    prev_link = f'<a class="nav-pill" href="../../{exam_filename(prev_ch)}">‹ Ch {prev_ch["num"]:02d} Exam</a>' if prev_ch else ''
    next_link = f'<a class="nav-pill" href="../../{exam_filename(next_ch)}">Ch {next_ch["num"]:02d} Exam ›</a>' if next_ch else ''
    rev_link = f'../../{rev_filename(ch)}'
    review_link = f'../../{ch["review"]}'

    year_opts = '<option value="ALL">Tất cả năm (2021–2026)</option>' + "".join(
        f'<option value="{y}">Năm {y}</option>' for y in years
    )
    paper_opts = '<option value="ALL">Tất cả Papers</option>' + "".join(
        f'<option value="P{p}">Paper {p}</option>' for p in papers_present
    )

    cards_html = []
    for n, q in enumerate(q_list, 1):
        qid = f"{q['paper_id']}_Q{q['qnum']}"
        qp_href = "../../" + url_for_root(q["qp_pdf"]) + f"#page={q['start_page']}"
        ms_href = "../../" + url_for_root(q["ms_pdf"])
        diag_badge = f'<span class="q-diag">🖼️ Có bảng/sơ đồ gốc (p.{q["start_page"]})</span>' if q["has_diagram"] else ''
        q_body_html = format_q_text_html(q["text"])
        ms_html = format_p4_ms_html(q["p4_ms_parts"]) if q["paper"] == 4 and q.get("p4_ms_parts") else format_ms_html(q["ms_entries"])
        txt_badges, txt_drawer = ("", "")
        txt_btn = ""
        if q.get("txt_files"):
            txt_badges, txt_drawer = build_txt_drawer_html(q["paper_id"], q["txt_files"], txt_manifest, path_prefix="../../python/")
            txt_btn = f'<button class="txt-toggle-btn" onclick="toggleTxtDrawer(this)">📄 Xem trước dữ liệu .txt ({len(q["txt_files"])})</button>'
        ta_cls = "q-textarea code-dark" if q["paper"] == 4 else "q-textarea"
        cards_html.append(f'''<article class="q-card" data-year="{q['year']}" data-paper="P{q['paper']}" data-marks="{q['marks']}">
  <div class="q-head">
    <div class="q-badges">
      <span class="q-num">Câu {n}</span>
      <span class="q-src">{html_lib.escape(q['paper_id'])} • Q{q['qnum']} ({q['season_name']} {q['year']} • P{q['paper']}{q['variant']})</span>
      <span class="q-marks">[{q['marks']} marks]</span>
      {diag_badge}{txt_badges}
    </div>
    <div class="q-pdf-links">
      <a class="pdf-link" href="{qp_href}" target="_blank">📄 QP PDF (p.{q['start_page']})</a>
      <a class="pdf-link" href="{ms_href}" target="_blank">🔑 MS PDF</a>
    </div>
  </div>
  <div class="q-body">
    {q_body_html}
  </div>
  <div class="q-work">
    <textarea class="{ta_cls}" data-qid="{html_lib.escape(qid)}" placeholder="Nhập bài làm của bạn cho {html_lib.escape(qid)} (tự động lưu cục bộ)..."></textarea>
  </div>
  <div class="q-foot">
    <div class="q-foot-actions">
      <button class="ms-toggle-btn" onclick="toggleMs(this)">👁️ Xem Mark Scheme chính thức</button>
      {txt_btn}
    </div>
    <span style="font-size:12px;color:#64748b;">Trang QP {q['start_page']}–{q['end_page']} • {q['marks']} marks</span>
  </div>
  {txt_drawer}
  <div class="ms-drawer">
    {ms_html}
  </div>
</article>''')

    full_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cambridge 9618 — Chapter {cnum:02d} Question Bank Exam: {html_lib.escape(ch["title"])}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/exam_shared.css">
{KATEX_HEAD}
</head>
<body>
<div class="container">
  <div class="top-nav">
    <div class="nav-links">
      <a class="nav-pill" href="../../index.html">🏠 Dashboard</a>
      <a class="nav-pill" href="{review_link}">📖 Chapter Review</a>
      <a class="nav-pill primary" href="{rev_link}">🧠 Chapter {cnum:02d} Revision</a>
    </div>
    <div class="nav-links">
      {prev_link}
      {next_link}
    </div>
  </div>

  <header class="exam-hero" style="background: {paper_gradient(ch["paper"])};">
    <h1>📝 Chapter {cnum:02d} Question-Bank Exam: {html_lib.escape(ch["title"])}</h1>
    <div class="hero-sub">{html_lib.escape(ch["vi"])}</div>
    <div class="hero-stats">
      <span class="stat-tag">Cambridge 9618 (2021–2026)</span>
      <span class="stat-tag">{total_q} Câu Hỏi Chính Thức</span>
      <span class="stat-tag">Tổng {total_marks} Marks</span>
      <span class="stat-tag">{ch["level"]} • {ch["paper"]}</span>
    </div>
  </header>

  <div class="toolbar">
    <div class="tb-group">
      <select id="yearFilter" class="tb-select" onchange="filterQuestions()">{year_opts}</select>
      <select id="paperFilter" class="tb-select" onchange="filterQuestions()">{paper_opts}</select>
      <input id="kwSearch" class="tb-input" type="text" placeholder="🔍 Lọc từ khóa trong chương..." oninput="filterQuestions()">
    </div>
    <div class="tb-group">
      <span id="examTimer" class="timer-pill">00:00:00</span>
      <button id="timerToggleBtn" class="tb-btn" onclick="toggleTimer(this)">▶ Bấm giờ</button>
      <button class="tb-btn" onclick="resetTimer()">↺</button>
      <button class="tb-btn" onclick="toggleAllMs(this)">👁️ Hiện toàn bộ Mark Scheme</button>
      <button class="tb-btn export" onclick="exportSubmission({cnum}, '{html_lib.escape(ch['title'])}')">📥 Xuất bài làm (.txt)</button>
    </div>
  </div>

  <div class="filter-info" id="visibleStats">Đang hiển thị {total_q} / {total_q} câu hỏi ({total_marks} marks)</div>

  {"".join(cards_html)}
</div>

<script>
{KATEX_SCRIPT}
{EXAM_JS}
setupAutosave({cnum});
</script>
</body>
</html>
'''
    out_path = os.path.join(WORKSPACE, exam_filename(ch))
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(full_html)
    return out_path


def export_skill_bank_and_hub(by_chapter: dict, txt_manifest: dict):
    """Slice SQL, Pseudocode, and Python Paper 4 questions directly from by_chapter (zero duplicate PDF reads)."""
    p4_list = []
    for ch_num in (23, 24, 26, 27):
        for q in by_chapter[ch_num]:
            if q["paper"] == 4:
                py_joined = "\n".join("\n".join(pt["python_code"]) for pt in q.get("p4_ms_parts", []))
                p4_list.append({
                    "paper_id": q["paper_id"],
                    "year": q["year"],
                    "season_name": q["season_name"],
                    "paper": q["paper"],
                    "variant": q["variant"],
                    "qnum": q["qnum"],
                    "start_page": q["start_page"],
                    "end_page": q["end_page"],
                    "marks": q["marks"],
                    "topic": classify_p4_topic(q["text"], py_joined),
                    "txt_files": q.get("txt_files", []),
                    "qp_pdf": url_for_root(q["qp_pdf"]),
                    "ms_pdf": url_for_root(q["ms_pdf"]),
                    "text": q["text"],
                    "ms_parts": q.get("p4_ms_parts", []),
                })
    p4_list.sort(key=lambda x: (-x["year"], x["paper_id"], x["qnum"]))

    book_items = extract_textbook_python_tasks()
    for it in book_items:
        it["pdf_rel"] = url_for_root(it["pdf_rel"])
        it["review_href"] = url_for_root(it["review_href"])
        it["revision_href"] = url_for_root(it["revision_href"])

    sql_list = []
    for q in by_chapter[10]:
        ms_txt = " ".join(" ".join(p["lines"]) for p in q["ms_entries"])
        comb = q["text"] + "\n" + ms_txt
        if re.search(r"\b(?:sql|select\s|create\s+table|insert\s+into|alter\s+table|update\s+\w+\s+set|delete\s+from|inner\s+join|group\s+by|order\s+by|ddl\b|dml\b)\b", comb, re.I):
            has_ddl = bool(re.search(r"\b(?:create\s+table|alter\s+table|primary\s+key|foreign\s+key|create\s+database|ddl\b)\b", comb, re.I))
            has_dml = bool(re.search(r"\b(?:select\b|insert\s+into|update\b|delete\b|inner\s+join|group\s+by|sum\(|count\(|dml\b)\b", comb, re.I))
            skind = "BOTH" if (has_ddl and has_dml) else ("DDL" if has_ddl else "DML")
            sql_list.append({
                "paper_id": q["paper_id"],
                "year": q["year"],
                "season_name": q["season_name"],
                "paper": q["paper"],
                "variant": q["variant"],
                "qnum": q["qnum"],
                "start_page": q["start_page"],
                "end_page": q["end_page"],
                "marks": q["marks"],
                "sql_kind": skind,
                "qp_pdf": url_for_root(q["qp_pdf"]),
                "ms_pdf": url_for_root(q["ms_pdf"]),
                "text": q["text"],
                "ms_entries": q["ms_entries"],
            })

    pseudo_list = []
    for ch_num in (11, 12, 13, 14):
        for q in by_chapter[ch_num]:
            if q["paper"] == 2 and re.search(r"\b(?:pseudocode|algorithm|procedure|function|write\s+(?:the\s+|program\s+)?code|complete\s+the\s+pseudocode)\b", q["text"], re.I):
                pseudo_list.append({
                    "ch": ch_num,
                    "paper_id": q["paper_id"],
                    "year": q["year"],
                    "season_name": q["season_name"],
                    "paper": q["paper"],
                    "variant": q["variant"],
                    "qnum": q["qnum"],
                    "start_page": q["start_page"],
                    "end_page": q["end_page"],
                    "marks": q["marks"],
                    "qp_pdf": url_for_root(q["qp_pdf"]),
                    "ms_pdf": url_for_root(q["ms_pdf"]),
                    "text": q["text"],
                    "ms_entries": q["ms_entries"],
                })
    pseudo_list.sort(key=lambda x: (-x["year"], x["ch"], x["paper_id"], x["qnum"]))

    payload = {
        "python_p4": p4_list,
        "python_sgk": book_items,
        "sql": sql_list,
        "pseudocode": pseudo_list,
        "txt_manifest": txt_manifest,
    }
    with open(SKILL_JS, "w", encoding="utf-8") as f:
        f.write("window.SKILL_BANK_DATA = " + json.dumps(payload, ensure_ascii=False) + ";\n")

    topic_counts = {}
    for q in p4_list:
        topic_counts[q["topic"]] = topic_counts.get(q["topic"], 0) + 1

    summary = {
        "python_p4_count": len(p4_list),
        "python_p4_marks": sum(q["marks"] for q in p4_list),
        "python_sgk_count": len(book_items),
        "sql_count": len(sql_list),
        "pseudocode_count": len(pseudo_list),
        "source_txt_count": len(txt_manifest.get("files", {})),
        "topic_counts": topic_counts,
    }
    with open(SKILL_META_JSON, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    build_unified_skill_shell(summary)
    print(f"Exported skill_bank_data.js & python/index.html: P4={len(p4_list)}, SGK={len(book_items)}, SQL={len(sql_list)}, Pseudo={len(pseudo_list)}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stats-only", action="store_true", help="Parse, classify, and print stats without writing HTML files")
    args = parser.parse_args()

    txt_manifest = generate_p4_sources()

    with open(MASTER_JSON, encoding="utf-8") as f:
        papers = json.load(f)

    by_chapter = {ch["num"]: [] for ch in CHAPTERS}
    total_q = 0
    matched_ms = 0

    for p in papers:
        qp_pdf = os.path.join(WORKSPACE, p["qp_pdf"])
        ms_pdf = os.path.join(WORKSPACE, p["ms_pdf"])
        qs = extract_qp_questions(qp_pdf)
        max_qn = max((q["qnum"] for q in qs), default=12)
        ms_map = extract_ms_questions(ms_pdf, max_qn)
        p4_ms_map = extract_p4_ms_with_indent(ms_pdf, max_qn) if p["paper"] == 4 else {}

        for q in qs:
            total_q += 1
            ms_entries = ms_map.get(q["qnum"], [])
            if ms_entries:
                matched_ms += 1
            if q["marks"] == 0 and ms_entries:
                ms_mks = sum(int(x) for e in ms_entries for x in re.findall(r"\d+", e["marks"]))
                q["marks"] = ms_mks
            ch_num = classify_question(p["paper"], q["text"], ms_entries)
            txt_files = sorted(set(re.findall(r"\b[A-Za-z0-9_-]+\.txt\b", q["text"]))) if p["paper"] == 4 else []
            by_chapter[ch_num].append({
                "paper_id": p["id"],
                "year": p["year"],
                "season_name": p["season_name"],
                "paper": p["paper"],
                "variant": p["variant"],
                "qnum": q["qnum"],
                "start_page": q["start_page"],
                "end_page": q["end_page"],
                "marks": q["marks"],
                "has_diagram": q["has_diagram"],
                "qp_pdf": p["qp_pdf"],
                "ms_pdf": p["ms_pdf"],
                "text": q["text"],
                "ms_entries": ms_entries,
                "p4_ms_parts": p4_ms_map.get(q["qnum"], []),
                "txt_files": txt_files,
            })

    # Cross-link Paper 1 Ch 06 Assembly coding / bit-manipulation / indirect-indexed questions into Ch 28 (Low-Level Programming)
    seen_ch28 = {(q["paper_id"], q["qnum"]) for q in by_chapter[28]}
    for q in by_chapter[6]:
        if re.search(r"\b(?:ldi\b|ldx\b|cmi\b|and\s+#|xor\s+#|or\s+#|lsl\s+#|lsr\s+#|bit\s+manipulation|bitmask|write\s+(?:the\s+)?assembly)\b", q["text"], re.I):
            key = (q["paper_id"], q["qnum"])
            if key not in seen_ch28:
                by_chapter[28].append(q)
                seen_ch28.add(key)

    # Sort each chapter chronologically newest-first, then paper/qnum
    for ch_num in by_chapter:
        by_chapter[ch_num].sort(key=lambda x: (-x["year"], x["paper"], x["paper_id"], x["qnum"]))

    ms_rate = (matched_ms / total_q * 100) if total_q else 0
    print(f"Total Papers: {len(papers)} | Total Extracted Qs: {total_q} | Matched MS: {matched_ms}/{total_q} ({ms_rate:.1f}%)")
    print("-" * 78)
    for ch in CHAPTERS:
        qs = by_chapter[ch["num"]]
        mks = sum(q["marks"] for q in qs)
        p_counts = {}
        for q in qs:
            p_counts[f"P{q['paper']}"] = p_counts.get(f"P{q['paper']}", 0) + 1
        print(f"Ch {ch['num']:02d} ({ch['paper']}) {ch['title'][:40]:40s} | Qs={len(qs):3d} | Marks={mks:4d} | {p_counts}")

    if args.stats_only:
        return

    # Save compact summary metadata JSON (and/or full by-chapter JSON)
    summary = {
        str(ch["num"]): {
            "count": len(by_chapter[ch["num"]]),
            "marks": sum(q["marks"] for q in by_chapter[ch["num"]]),
            "years": sorted(set(q["year"] for q in by_chapter[ch["num"]])),
        }
        for ch in CHAPTERS
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"\nSaved chapter stats index to {os.path.relpath(OUT_JSON, WORKSPACE)}")

    for idx in range(len(CHAPTERS)):
        build_exam_html(idx, by_chapter[CHAPTERS[idx]["num"]], txt_manifest)
    print(f"Built {len(CHAPTERS)} Question-Bank Chapter Exams in exam/by_chapter/.")

    export_skill_bank_and_hub(by_chapter, txt_manifest)


if __name__ == "__main__":
    main()
