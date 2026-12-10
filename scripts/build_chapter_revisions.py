#!/usr/bin/env python3
"""
Build 27 standardized single-chapter Revision HTML files in revisions/by_chapter/
by splitting the 14 paired Master_Revision_Chapter*.html files, converting all dark
styles to the unified Light Academic Theme, and guaranteeing 4 complete tabs per chapter:
  1. Core Blueprint & Keywords
  2. Matrices, Formulas & Visuals
  3. Examiner Traps & Case Studies
  4. Oral Flashcards & Quick Drill
"""

import glob
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from chapters_meta import CHAPTERS, rev_filename, exam_filename

OUT_DIR = os.path.join(WORKSPACE, "revisions", "by_chapter")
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

# Paired source mapping: ch_num -> (source_file, primary_tab_id, matrix_tab_id, traps_tab_id, qa_tab_id)
SOURCE_MAP = {
    1:  ("Master_Revision_Chapter1_2.html",   "tab-ch1",  "tab-formulas",    "tab-cases",    None),
    2:  ("Master_Revision_Chapter1_2.html",   "tab-ch2",  "tab-formulas",    "tab-cases",    None),
    3:  ("Master_Revision_Chapter3_4.html",   "tab-ch3",  "tab-summary",     "tab-cases",    None),
    4:  ("Master_Revision_Chapter3_4.html",   "tab-ch4",  "tab-summary",     "tab-cases",    None),
    5:  ("Master_Revision_Chapter5_6.html",   "tab-ch5",  "tab-matrix",      "tab-cases",    None),
    6:  ("Master_Revision_Chapter5_6.html",   "tab-ch6",  "tab-matrix",      "tab-cases",    None),
    7:  ("Master_Revision_Chapter7_8.html",   "tab-ch7",  "tab-matrix",      "tab-cases",    None),
    8:  ("Master_Revision_Chapter7_8.html",   "tab-ch8",  "tab-matrix",      "tab-cases",    None),
    9:  ("Master_Revision_Chapter9_10.html",  "tab-ch9",  "tab-matrix",      "tab-cases",    None),
    10: ("Master_Revision_Chapter9_10.html",  "tab-ch10", "tab-matrix",      "tab-cases",    None),
    11: ("Master_Revision_Chapter11_12.html", "tab-ch11", "tab-matrix",      "tab-cases",    None),
    12: ("Master_Revision_Chapter11_12.html", "tab-ch12", "tab-matrix",      "tab-cases",    None),
    13: ("Master_Revision_Chapter12_13.html", "tab-ch13", "tab-matrix",      "tab-cases",    None),
    14: ("Master_Revision_Chapter14_15.html", "tab-ch14", "tab-matrix",      "tab-cases",    None),
    15: ("Master_Revision_Chapter14_15.html", "tab-ch15", "tab-matrix",      "tab-cases",    None),
    16: ("Master_Revision_Chapter16_17.html", "tab-ch16", "tab-comparisons", "tab-pitfalls", "tab-qa"),
    17: ("Master_Revision_Chapter16_17.html", "tab-ch17", "tab-comparisons", "tab-pitfalls", "tab-qa"),
    18: ("Master_Revision_Chapter18_19.html", "tab-ch18", "tab-visuals",     "tab-pitfalls", "tab-qa"),
    19: ("Master_Revision_Chapter18_19.html", "tab-ch19", "tab-visuals",     "tab-pitfalls", "tab-qa"),
    20: ("Master_Revision_Chapter20_21.html", "tab-ch20", "tab-compare",     "tab-traps",    "tab-flashcards"),
    21: ("Master_Revision_Chapter20_21.html", "tab-ch21", "tab-compare",     "tab-traps",    "tab-flashcards"),
    22: ("Master_Revision_Chapter22_23.html", "tab-ch22", "tab-compare",     "tab-traps",    "tab-flashcards"),
    23: ("Master_Revision_Chapter22_23.html", "tab-ch23", "tab-compare",     "tab-traps",    "tab-flashcards"),
    24: ("Master_Revision_Chapter24_25.html", "tab-ch24", "tab-compare",     "tab-traps",    "tab-flashcards"),
    25: ("Master_Revision_Chapter24_25.html", "tab-ch25", "tab-compare",     "tab-traps",    "tab-flashcards"),
    26: ("Master_Revision_Chapter26_27.html", "tab-ch26", "tab-compare",     "tab-traps",    "tab-flashcards"),
    27: ("Master_Revision_Chapter26_27.html", "tab-ch27", "tab-compare",     "tab-traps",    "tab-flashcards"),
    28: ("Master_Revision_Chapter28_29.html", "tab-ch28", "tab-compare",     "tab-traps",    "tab-flashcards"),
    29: ("Master_Revision_Chapter28_29.html", "tab-ch29", "tab-compare",     "tab-traps",    "tab-flashcards"),
}

# Topic keyword regexes used to accurately split shared Matrix / Traps / Q&A blocks between Ch A and Ch B
CH_KEYWORDS = {
    1:  r"\b(binary|denary|hexadecimal|bcd|two'?s complement|overflow|kibibyte|mebibyte|gibibyte|kilobyte|megabyte|bitmap|vector|pixel|colour depth|nyquist|sampling|lossy|lossless|rle|run-length|ascii|unicode|amplitude|quantisation|sound|image)\b",
    2:  r"\b(star|bus|mesh|csma/cd|jam signal|ethernet|router|switch|wap|nic|fibre|copper|coaxial|twisted pair|ipv4|ipv6|subnet|dns|url|mac address|packet|cloud|client-server|peer-to-peer|lan|wan|wifi|bluetooth)\b",
    3:  r"\b(embedded|dram|sram|rom|prom|eprom|eeprom|hdd|ssd|nand|nor flash|floating gate|control gate|optical|laser|blu-ray|dvd|sensor|actuator|monitoring|control system|microprocessor|cache|virtual memory)\b",
    4:  r"\b(logic gate|truth table|and gate|or gate|not gate|nand|nor|xor|boolean|logic circuit|half-adder|waveform|combinational|gate)\b",
    5:  r"\b(von neumann|register|pc\b|mar\b|mdr\b|cir\b|acc\b|ix\b|sr\b|alu\b|cu\b|control unit|fetch-execute|f-e|rtn|register transfer|interrupt|isr|usb|hdmi|vga|address bus|data bus|control bus|clock speed|cores)\b",
    6:  r"\b(assembly|assembler|two-pass|symbol table|opcode|operand|immediate|direct|indirect|indexed|relative|ldm|ldd|ldi|ldx|ldr|sto|lsl|lsr|and #|xor #|or #|bitmask|masking|machine code)\b",
    7:  r"\b(operating system|\bos\b|utility|defragment|disk repair|backup|formatter|dll|dynamic link|library|compiler|interpreter|ide|prettyprinting|breakpoints|single stepping|translator|object code|process management|memory management)\b",
    8:  r"\b(security|privacy|integrity|malware|virus|worm|spyware|trojan|phishing|pharming|firewall|proxy|encryption|biometric|parity|checksum|check digit|echo check|validation|verification|authentication|digital)\b",
    9:  r"\b(ethic|ieee|acm|copyright|ownership|licence|license|commercial|open source|shareware|freeware|plagiarism|piracy|artificial intelligence impact)\b",
    10: r"\b(database|relational|table|primary key|foreign key|candidate key|entity|er diagram|1nf|2nf|3nf|normalis|data dictionary|sql|ddl|dml|select|create table|insert into|update|delete from|inner join|group by|referential integrity|redundancy)\b",
    11: r"\b(computational thinking|abstraction|decomposition|flowchart|stepwise|algorithm design|pattern recognition)\b",
    12: r"\b(subroutine|procedure|function|byval|byref|parameter|structure chart|solid circle|open circle|diamond|loop arc|modular|stepwise refinement|trace table|dry-run|dry run|swap\()\b",
    13: r"\b(record|type\b|endtype|array|1d|2d|text file|openfile|readfile|writefile|eof|stack|queue|linked list|adt|abstract data|pointer|lifo|fifo|null pointer|free list)\b",
    14: r"\b(string|left\(|right\(|mid\(|length\(|lcase|ucase|to_upper|to_lower|asc\(|chr\(|div\b|mod\b|loop|for\.\.\.next|repeat\.\.\.until|while\.\.\.do|concatenation|built-in)\b",
    15: r"\b(pdlc|waterfall|iterative|rad\b|rapid application|syntax error|logic error|run-time|runtime|white-box|black-box|stub testing|walkthrough|test data|normal|abnormal|extreme|boundary|maintenance|corrective|adaptive|perfective|alpha|beta)\b",
    16: r"\b(enumerated|pointer|set type|serial file|sequential|random file|hashing|collision|floating-point|floating point|mantissa|exponent|normalis|underflow|overflow|precision|two's complement.*mantissa)\b",
    17: r"\b(circuit switching|packet switching|tcp/ip|application layer|transport layer|internet layer|link layer|encapsulation|http|ftp|smtp|pop3|imap|bittorrent|tracker|swarm|leecher|seeder|choking)\b",
    18: r"\b(risc|cisc|pipelining|pipeline|hazard|operand forwarding|stall|flush|flynn|sisd|simd|misd|mimd|virtual machine|guest os|host os|hypervisor|bytecode|control unit.*microcode|load-store)\b",
    19: r"\b(half adder|full adder|flip-flop|sr flip|jk flip|latch|karnaugh|k-map|gray code|de morgan|boolean algebra|sum of products|sop|absorptive|distributive|invalid state|clock pulse)\b",
    20: r"\b(paging|page frame|segmentation|thrashing|pcb|process control block|scheduling|round robin|sjf|ready|running|blocked|lexical analysis|syntax analysis|code generation|optimisation|bnf|rpn|reverse polish|syntax diagram|symbol table|token|multi-tasking)\b",
    21: r"\b(symmetric|asymmetric|public key|private key|digital signature|hash|digest|certificate|ca\b|pki|ssl|tls|handshake|quantum|qkd|photon|polarisation|eavesdrop|session key|non-repudiation)\b",
    22: r"\b(dijkstra|a\*|heuristic|admissible|pathfinding|machine learning|supervised|unsupervised|reinforcement|reward|clustering|artificial neural|ann\b|deep learning|backpropagation|hidden layer|weight|bias|activation|regression|classification)\b",
    23: r"\b(binary search|linear search|bubble sort|insertion sort|linked list|binary tree|bst|traversal|in-order|pre-order|post-order|hash table|graph|adjacency|big o|o\(1\)|o\(log|o\(n|o\(2\^n|complexity|space complexity|adt)\b",
    24: r"\b(recursion|recursive|base case|general case|winding|unwinding|call stack|stack frame|tail recursion|iteration|stack overflow|power\(|factorial|fibonacci)\b",
    25: r"\b(paradigm|imperative|procedural|low-level|machine-dependent|declarative|prolog|fact|rule|goal|query|backtracking|object-oriented|oop.*paradigm)\b",
    26: r"\b(serial|sequential|random-access|random access|seek|getrecord|putrecord|openfile|closefile|pickle|eoferror|filenotfound|ioerror|exception|try|except|catch|finally|raising|record type|user-defined record|hashing.*file)\b",
    27: r"\b(encapsulation|private attribute|getter|setter|method|constructor|__init__|inheritance|superclass|subclass|super\(\)|is-a|polymorphism|overriding|overloading|containment|aggregation|has-a|uml|abstract class|garbage collection|destructor)\b",
    28: r"\b(assembly|assembler|ldm|ldd|ldi|ldx|ldr|mov|sto|cmi|jpe|jpn|lsl|lsr|and #|xor #|or #|accumulator|\bacc\b|\bix\b|symbolic address|relative address|base register|indirect addressing|indexed addressing|bit manipulation|bit masking|bcd|two's complement.*xor)\b",
    29: r"\b(declarative|prolog|swi-prolog|knowledge base|predicate|arity|atom|instantiat|backtracking|anonymous variable|\[h\|t\]|append|member|assert|retractall|writeList|ancestor|creep|redo|clause|full stop)\b",
}


def extract_div_by_id(html: str, div_id: str) -> str:
    """Extract inner HTML of a <div id="..."> using balanced <div> nesting."""
    m = re.search(rf'<div[^>]*id="{re.escape(div_id)}"[^>]*>', html)
    if not m:
        return ""
    start = m.end()
    depth = 1
    for tag in re.finditer(r"<(/?)div\b[^>]*>", html[start:], re.I):
        if tag.group(1) == "/":
            depth -= 1
            if depth == 0:
                return html[start:start + tag.start()]
        else:
            depth += 1
    return ""


def extract_balanced_tag(fragment: str, pos: int, tag_name: str):
    """Given fragment starting at <tag_name ...> at pos, return (full_elem_html, next_pos)."""
    m = re.match(rf"<{tag_name}\b[^>]*>", fragment[pos:], re.I)
    if not m:
        return None, pos + 1
    abs_start = pos
    abs_after_open = pos + m.end()
    depth = 1
    for t in re.finditer(rf"<(/?){tag_name}\b[^>]*>", fragment[abs_after_open:], re.I):
        if t.group(1) == "/":
            depth -= 1
            if depth == 0:
                end = abs_after_open + t.end()
                return fragment[abs_start:end], end
        else:
            depth += 1
    return fragment[abs_start:], len(fragment)


def strip_tags(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def score_chapter(text: str, ch_a: int, ch_b: int) -> int:
    """Return winning chapter (ch_a or ch_b) based on keyword hits; Ch number mention beats all."""
    t = text.lower()
    # Explicit "Chapter X" / "Ch X" tag
    m_ch = re.search(r"\b(?:chapter|ch)\s*(\d{1,2})\b", t)
    if m_ch:
        explicit = int(m_ch.group(1))
        if explicit == ch_a:
            return ch_a
        if explicit == ch_b:
            return ch_b
    hits_a = len(re.findall(CH_KEYWORDS[ch_a], t, re.I))
    hits_b = len(re.findall(CH_KEYWORDS[ch_b], t, re.I))
    if hits_b > hits_a:
        return ch_b
    return ch_a


def split_blocks_by_chapter(fragment: str, target_ch: int, ch_a: int, ch_b: int, mode: str) -> str:
    """
    Split secondary tab HTML fragment (tables, matrices, formulas, visuals, traps, cases, flashcards)
    so only blocks belonging to target_ch are retained (or shared/single-ch blocks).
    """
    if not fragment.strip():
        return ""

    # Unwrap a single outer <div class="card">...</div> if it wraps multiple sub-sections
    trimmed = fragment.strip()
    if trimmed.startswith("<div class=\"card\"") or trimmed.startswith('<div class="card"'):
        elem, after = extract_balanced_tag(trimmed, 0, "div")
        if elem and not trimmed[after:].strip():
            # strip outer <div class="card"> and trailing </div>
            inner = re.sub(r'^<div[^>]*>\s*', '', elem, count=1)
            inner = re.sub(r'\s*</div>\s*$', '', inner, count=1)
            # drop top-level generic <h2>...</h2> header inside the outer card
            inner = re.sub(r'^\s*<h2[^>]*>.*?</h2>\s*', '', inner, count=1, flags=re.S)
            fragment = inner

    # Special handling for flashcard grids (Ch 20-27)
    if mode == "flashcards" and "flashcard-grid" in fragment:
        cards = []
        idx = 0
        while True:
            m = re.search(r'<div class="flashcard"[^>]*>', fragment[idx:])
            if not m:
                break
            fc_html, next_idx = extract_balanced_tag(fragment, idx + m.start(), "div")
            cards.append(fc_html)
            idx = next_idx
        kept = [c for c in cards if score_chapter(strip_tags(c), ch_a, ch_b) == target_ch]
        if not kept:
            kept = cards[:4]
        return '<div class="flashcard-grid">\n' + "\n".join(kept) + "\n</div>"

    # Special handling for accordion Q&A (Ch 16-19: button.acc-btn + div.acc-content)
    if mode == "flashcards" and "acc-btn" in fragment:
        pairs = re.findall(
            r'<button class="acc-btn"[^>]*>(.*?)</button>\s*<div class="acc-content"[^>]*>(.*?)</div>',
            fragment, re.S
        )
        cards = []
        for q_raw, a_raw in pairs:
            q_clean = re.sub(r"\s*▼\s*$", "", strip_tags(q_raw)).strip()
            q_clean = re.sub(r"^Q\d+:\s*", "", q_clean)
            if score_chapter(q_clean + " " + strip_tags(a_raw), ch_a, ch_b) == target_ch:
                cards.append(f'''<div class="flashcard" onclick="toggleFc(this)">
  <div class="fc-tag">Ch {target_ch:02d} • Oral Q&amp;A Drill (Bấm để lật đáp án)</div>
  <div class="fc-q">{q_clean}</div>
  <div class="fc-ans">{a_raw.strip()}</div>
</div>''')
        return '<div class="flashcard-grid">\n' + "\n".join(cards) + "\n</div>" if cards else ""

    # Generic chunking: group headings (h3/h4) with their immediate following block (table, svg, callout, formula, etc.),
    # or split standalone div blocks (.case-card, .warn-box, .callout, .tip-box, .table-scroll, table)
    items = []
    pos = 0
    n = len(fragment)
    pending_heading = ""
    while pos < n:
        # Skip whitespace/comments
        ws = re.match(r"(\s+|<!--.*?-->)+", fragment[pos:], re.S)
        if ws:
            pos += ws.end()
            continue
        m_tag = re.match(r"<([a-zA-Z0-9]+)\b", fragment[pos:])
        if not m_tag:
            pos += 1
            continue
        tname = m_tag.group(1).lower()
        if tname in ("h2", "h3", "h4"):
            m_close = re.search(rf"</{tname}>", fragment[pos:], re.I)
            if m_close:
                pending_heading += fragment[pos:pos + m_close.end()] + "\n"
                pos += m_close.end()
                continue
        if tname in ("div", "table", "svg", "p", "ul", "ol"):
            elem, next_pos = extract_balanced_tag(fragment, pos, tname)
            pos = next_pos
            if tname == "table":
                # If a table is for Keyword Quick-Check Matrix with many rows covering both chapters, filter rows!
                rows = re.findall(r"<tr\b[^>]*>.*?</tr>", elem, re.S | re.I)
                if len(rows) >= 5 and mode == "matrices" and ("Keyword" in fragment or "Quick-Check" in fragment or "Topic" in rows[0]):
                    hdr = rows[0]
                    kept_rows = [r for r in rows[1:] if score_chapter(strip_tags(r), ch_a, ch_b) == target_ch]
                    if kept_rows:
                        table_cls = ' class="revision-table"' if "revision-table" in elem else ' class="data-table"'
                        items.append(pending_heading + f"<div class=\"table-scroll\"><table{table_cls}>\n" + hdr + "\n" + "\n".join(kept_rows) + "\n</table></div>")
                        pending_heading = ""
                        continue
            # Also check if a div.table-scroll wraps a multi-row matrix table
            if tname == "div" and "table-scroll" in elem and mode == "matrices":
                rows = re.findall(r"<tr\b[^>]*>.*?</tr>", elem, re.S | re.I)
                if len(rows) >= 5 and ("Keyword" in elem or "Quick-Check" in elem or "Topic" in rows[0] or "Component" in rows[0]):
                    hdr = rows[0]
                    kept_rows = [r for r in rows[1:] if score_chapter(strip_tags(r), ch_a, ch_b) == target_ch]
                    if kept_rows:
                        items.append(pending_heading + '<div class="table-scroll"><table class="revision-table">\n' + hdr + "\n" + "\n".join(kept_rows) + "\n</table></div>")
                        pending_heading = ""
                        continue

            items.append(pending_heading + elem)
            pending_heading = ""
        else:
            pos += 1

    # Filter collected items by chapter relevance
    kept = []
    for it in items:
        txt = strip_tags(it)
        if not txt and "<svg" not in it:
            continue
        if score_chapter(txt, ch_a, ch_b) == target_ch:
            kept.append(it)

    return "\n".join(kept)


def generate_flashcards_for_ch(ch_num: int, blueprint_html: str, matrices_html: str, traps_html: str) -> str:
    """
    Create interactive click-to-reveal flashcards for Chapters 1-15 (and supplement Ch 16-27 if < 6)
    from Keyword Matrix rows, Formula callouts, Case Studies, and Chapter Review .q-box / .data-table.
    """
    cards = []
    seen_q = set()

    def add_card(tag: str, q: str, a: str):
        q_norm = re.sub(r"\s+", " ", strip_tags(q)).strip()
        a_norm = a.strip()
        if not q_norm or not a_norm or q_norm.lower() in seen_q or len(q_norm) < 4:
            return
        seen_q.add(q_norm.lower())
        cards.append(f'''<div class="flashcard" onclick="toggleFc(this)">
  <div class="fc-tag">Ch {ch_num:02d} • {tag}</div>
  <div class="fc-q">{q_norm}</div>
  <div class="fc-ans">{a_norm}</div>
</div>''')

    # 1. From Matrix / Summary tables in Tab 2
    for tr in re.findall(r"<tr\b[^>]*>(.*?)</tr>", matrices_html + "\n" + blueprint_html, re.S | re.I):
        tds = re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", tr, re.S | re.I)
        if len(tds) >= 2 and "<th" not in tr[:30].lower():
            term = strip_tags(tds[0])
            defn = " — ".join(tds[1].strip() if i == 1 else strip_tags(c) for i, c in enumerate(tds[1:], 1))
            if 3 <= len(term) <= 90 and len(strip_tags(defn)) >= 8:
                add_card("Barem Keyword", f"Define / Explain Cambridge 9618 key concept: {term}", defn)

    # 2. From Case Studies in Tab 3
    for cm in re.finditer(r'<div class="case-card"[^>]*>', traps_html):
        case_html, _ = extract_balanced_tag(traps_html, cm.start(), "div")
        if not case_html:
            continue
        qh = re.search(r"<h3[^>]*>(.*?)</h3>", case_html, re.S)
        ans_m = re.search(r'(?:Full Credit|Correct Cambridge Answer|Mark Scheme)[^:]*:</span>\s*(.*)', case_html, re.S | re.I)
        if qh and ans_m:
            # Remove trailing outer closing </div>s from case_html slice cleanly
            ans_clean = re.sub(r'</?div[^>]*>', '', ans_m.group(1)).strip()
            add_card("Exam Case Study", strip_tags(qh.group(1)), ans_clean)

    # 3. Supplement from Chapter Review HTML (.q-box, .kc-box, or tables) if fewer than 8 cards
    if len(cards) < 8:
        ch_meta = next(c for c in CHAPTERS if c["num"] == ch_num)
        rev_path = os.path.join(WORKSPACE, ch_meta["review"])
        if os.path.exists(rev_path):
            rhtml = open(rev_path, encoding="utf-8").read()
            for qm in re.finditer(r'<div class="q-header"[^>]*>', rhtml):
                hdr_html, after_hdr = extract_balanced_tag(rhtml, qm.start(), "div")
                hdr_clean = re.sub(r'<span class="toggle-btn"[^>]*>.*?</span>', '', hdr_html, flags=re.S)
                q_txt = strip_tags(hdr_clean).replace("Click to reveal Mark Scheme", "").replace("Toggle Mark Scheme", "").strip()
                m_body = re.search(r'<div class="q-body"[^>]*>', rhtml[after_hdr:after_hdr + 80])
                if m_body:
                    body_html, _ = extract_balanced_tag(rhtml, after_hdr + m_body.start(), "div")
                    if body_html:
                        inner_body = re.sub(r'^<div[^>]*>\s*', '', body_html, count=1)
                        inner_body = re.sub(r'\s*</div>\s*$', '', inner_body, count=1)
                        add_card("Past Paper Drill", q_txt, inner_body)
            if len(cards) < 8:
                for kcm in re.finditer(r'<div class="(?:kc-box|quiz-box)"[^>]*>', rhtml):
                    kc_html, _ = extract_balanced_tag(rhtml, kcm.start(), "div")
                    if not kc_html:
                        continue
                    ans_m = re.search(r'(?:Answer|Đáp án|Explanation)[^:]*:(.*)', kc_html, re.S | re.I)
                    q_part = re.sub(r'(?:Answer|Đáp án).*', '', kc_html, flags=re.S | re.I)
                    if ans_m and len(strip_tags(q_part)) >= 8:
                        ans_clean = re.sub(r'</?div[^>]*>', '', ans_m.group(1)).strip()
                        add_card("Knowledge Check", strip_tags(q_part), ans_clean)
            if len(cards) < 8:
                for tr in re.findall(r"<tr\b[^>]*>(.*?)</tr>", rhtml, re.S | re.I):
                    if len(cards) >= 10:
                        break
                    tds = re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S | re.I)
                    if len(tds) >= 2:
                        term = strip_tags(tds[0])
                        defn = " — ".join(t.strip() for t in tds[1:])
                        if 2 <= len(term) <= 85 and len(strip_tags(defn)) >= 5:
                            add_card("Chapter Review Concept", f"Key Concept / Truth or Rule: {term}", defn)

    cards = cards[:12]
    return '<div class="flashcard-grid">\n' + "\n".join(cards) + "\n</div>"


def supplement_matrices_and_traps(ch_num: int, matrices_html: str, traps_html: str):
    """Ensure every single chapter has non-empty Tab 2 (Matrices/Visuals) and Tab 3 (Traps/Cases)."""
    ch_meta = next(c for c in CHAPTERS if c["num"] == ch_num)
    rev_path = os.path.join(WORKSPACE, ch_meta["review"])
    rhtml = open(rev_path, encoding="utf-8").read() if os.path.exists(rev_path) else ""

    if len(strip_tags(matrices_html)) < 80 and rhtml:
        tables = re.findall(r'(?:<div class="table-scroll">\s*)?<table\b[^>]*>.*?</table>(?:\s*</div>)?', rhtml, re.S)
        diagrams = []
        idx = 0
        while len(diagrams) < 2:
            m = re.search(r'<div class="(?:diagram-box|diagram-container)"[^>]*>', rhtml[idx:])
            if not m:
                break
            elem, nxt = extract_balanced_tag(rhtml, idx + m.start(), "div")
            diagrams.append(elem)
            idx = nxt
        suppl = tables[:2] + diagrams[:1]
        if suppl:
            matrices_html += '<div class="card"><h2>📊 Summary Matrices &amp; Visuals from Chapter Review</h2>' + "\n".join(suppl) + "</div>"

    if len(strip_tags(traps_html)) < 80 and rhtml:
        tips = []
        idx = 0
        while True:
            m = re.search(r'<div class="(?:callout (?:exam-tip|concept)|callout-warn|callout-rule|kc-box)"[^>]*>', rhtml[idx:])
            if not m:
                break
            elem, nxt = extract_balanced_tag(rhtml, idx + m.start(), "div")
            tips.append(elem)
            idx = nxt
            if len(tips) >= 4:
                break
        if tips:
            traps_html += '<div class="card"><h2>🚨 Examiner Warnings &amp; Key Checks</h2>' + "\n".join(tips) + "</div>"

    return matrices_html, traps_html


def normalize_light_theme(html: str) -> str:
    """
    Convert any residual dark-theme inline colors to Light Academic Theme,
    ensure all tables are wrapped in .table-scroll, and keep code blocks dark.
    """
    # Replace cyan/light-blue heading inline colors intended for dark backgrounds
    html = html.replace("color: #38bdf8", "color: #0369a1")
    html = html.replace("color:#38bdf8", "color:#0369a1")
    html = html.replace("color: #60a5fa", "color: #1d4ed8")
    html = html.replace("color:#60a5fa", "color:#1d4ed8")
    html = html.replace("color: #7dd3fc", "color: #0369a1")
    # Update inline onclick="toggleAcc('id')" -> toggleAcc(this) or keep id-based compatibility
    # Wrap bare <table> in <div class="table-scroll"> if not already wrapped
    parts = re.split(r'(<div class="table-scroll">\s*<table[\s\S]*?</table>\s*</div>)', html)
    out = []
    for i, part in enumerate(parts):
        if i % 2 == 1:
            out.append(part)
        else:
            part = re.sub(r"(<table\b[\s\S]*?</table>)", lambda m: f'<div class="table-scroll">\n{m.group(1)}\n</div>', part)
            out.append(part)
    return "".join(out)


def paper_gradient(paper: str) -> str:
    return {
        "P1": "linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%)",
        "P2": "linear-gradient(135deg, #0f766e 0%, #0284c7 100%)",
        "P3": "linear-gradient(135deg, #312e81 0%, #6d28d9 100%)",
        "P4": "linear-gradient(135deg, #1e1b4b 0%, #4338ca 100%)",
    }[paper]


UNIFIED_CSS = r'''
:root {
  --primary: #1e3a8a;
  --primary-accent: #2563eb;
  --accent-red: #dc2626;
  --accent-green: #059669;
  --accent-amber: #d97706;
  --accent-purple: #7c3aed;
  --accent-cyan: #0284c7;
  --bg: #f8fafc;
  --card-bg: #ffffff;
  --text: #0f172a;
  --text-muted: #475569;
  --border: #cbd5e1;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  overflow-x: clip;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.65;
}
body { padding: 20px 16px 48px; }
.container { max-width: 1080px; margin: 0 auto; }

/* CROSS-NAV BAR */
.top-nav {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
  gap: 10px; margin-bottom: 14px; font-size: 13px;
}
.nav-links { display: flex; flex-wrap: wrap; gap: 8px; }
.nav-pill {
  display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px;
  border-radius: 8px; text-decoration: none; font-weight: 600; font-size: 12.5px;
  background: #ffffff; color: #1e293b; border: 1px solid #cbd5e1; transition: all 0.15s;
}
.nav-pill:hover { background: #eff6ff; border-color: #2563eb; color: #1d4ed8; }
.nav-pill.primary { background: #2563eb; color: #ffffff; border-color: #2563eb; }
.nav-pill.primary:hover { background: #1d4ed8; }

/* HEADER */
header.rev-hero {
  color: #ffffff; padding: 28px; border-radius: 14px; margin-bottom: 20px;
  box-shadow: 0 8px 24px rgba(15, 23, 42, 0.14);
}
header.rev-hero h1 { font-size: 24px; font-weight: 800; line-height: 1.25; margin-bottom: 6px; }
.hero-sub { font-size: 14px; color: rgba(255,255,255,0.92); margin-bottom: 12px; }
.header-meta { display: flex; flex-wrap: wrap; gap: 8px; font-size: 12.5px; }
.meta-tag { background: rgba(255,255,255,0.18); padding: 4px 11px; border-radius: 6px; font-weight: 600; color: #ffffff; }

/* 4-TAB NAVIGATION */
.nav-tabs {
  display: flex; gap: 8px; margin-bottom: 20px; flex-wrap: wrap;
  position: sticky; top: 8px; z-index: 100;
  background: rgba(248, 250, 252, 0.96); backdrop-filter: blur(8px);
  padding: 8px 0; border-bottom: 1px solid #e2e8f0;
}
.tab-btn {
  background: #ffffff; border: 1.5px solid #cbd5e1; padding: 10px 16px; border-radius: 9px;
  font-weight: 700; cursor: pointer; transition: all 0.18s; color: #475569; font-size: 13.5px;
}
.tab-btn:hover { background: #f1f5f9; color: #0f172a; border-color: #94a3b8; }
.tab-btn.active {
  background: #2563eb; color: #ffffff; border-color: #2563eb;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
}

.tab-content { display: none; }
.tab-content.active { display: block; animation: fadeIn 0.2s ease-out; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }

/* CARDS & TYPOGRAPHY */
.card {
  background: var(--card-bg); border-radius: 12px; padding: 22px 24px;
  margin-bottom: 18px; border: 1px solid #e2e8f0; box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}
.card-title, .card h2 {
  font-size: 18.5px; font-weight: 800; color: #1e3a8a; margin-bottom: 14px;
  border-bottom: 2px solid #e2e8f0; padding-bottom: 8px; display: flex; flex-wrap: wrap;
  align-items: center; justify-content: space-between; gap: 8px;
}
h3 { font-size: 15.5px; font-weight: 700; color: #0f172a; margin: 16px 0 8px; }
h4 { font-size: 14.5px; font-weight: 700; color: #0369a1; margin: 14px 0 6px; }
p { margin: 8px 0; color: #1e293b; }
ul, ol { padding-left: 22px; margin: 8px 0; }
li { margin-bottom: 5px; color: #1e293b; }

/* HIGHLIGHTS & CALLOUTS */
.kw-red { color: #dc2626; font-weight: 800; }
.kw-green { color: #047857; font-weight: 800; }
.kw-blue { color: #1d4ed8; font-weight: 800; }
.highlight-term { background: #fee2e2; color: #991b1b; padding: 2px 6px; border-radius: 4px; font-weight: 700; font-size: 13px; }
.ms-point { background: #d1fae5; color: #065f46; padding: 2px 6px; border-radius: 4px; font-weight: 700; font-size: 13px; }

.callout, .callout-rule, .callout-trap, .callout-warn, .callout-ms, .warn-box, .tip-box, .key-box, .case-card, .kc-box {
  border-radius: 8px; padding: 14px 18px; margin: 14px 0; font-size: 14px; color: #0f172a;
}
.callout { background: #f0f9ff; border: 1px solid #bae6fd; border-left: 5px solid #0284c7; }
.callout.concept { background: #faf5ff; border: 1px solid #ddd6fe; border-left: 5px solid #7c3aed; }
.callout.exam-tip, .callout-trap, .callout-warn, .warn-box { background: #fef2f2; border: 1px solid #fecaca; border-left: 5px solid #dc2626; }
.callout-rule, .key-box { background: #fffbeb; border: 1px solid #fde68a; border-left: 5px solid #d97706; }
.callout-ms, .tip-box { background: #ecfdf5; border: 1px solid #a7f3d0; border-left: 5px solid #059669; }
.callout-title { font-weight: 800; margin-bottom: 6px; color: #0f172a; display: flex; align-items: center; gap: 6px; }
.case-card, .kc-box { background: #f8fafc; border: 1px solid #cbd5e1; border-left: 5px solid #2563eb; }

.score-badge { display: inline-block; padding: 3px 9px; border-radius: 6px; font-size: 12px; font-weight: 800; margin-bottom: 6px; }
.badge-0 { background: #fee2e2; color: #991b1b; }
.badge-50 { background: #fef3c7; color: #92400e; }
.badge-100 { background: #d1fae5; color: #065f46; }

/* TABLES */
.table-scroll { overflow-x: auto; -webkit-overflow-scrolling: touch; margin: 14px 0; border-radius: 8px; }
table.revision-table, table.dark-table, table.data-table, table.review-table {
  width: 100%; border-collapse: collapse; font-size: 13.5px; background: #ffffff;
}
table.revision-table th, table.dark-table th, table.data-table th, table.review-table th {
  background: #1e293b; color: #ffffff; text-align: left; padding: 11px 13px; border: 1px solid #334155; font-weight: 700;
}
table.revision-table td, table.dark-table td, table.data-table td, table.review-table td {
  padding: 10px 13px; border: 1px solid #cbd5e1; vertical-align: top; color: #0f172a;
}
table.revision-table tr:nth-child(even), table.dark-table tr:nth-child(even), table.data-table tr:nth-child(even), table.review-table tr:nth-child(even) {
  background: #f8fafc;
}

/* CODE & INLINE */
pre, .code-box, .code-block {
  background: #0f172a !important; color: #f8fafc !important;
  font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 12.8px; line-height: 1.55; padding: 14px 16px; border-radius: 8px;
  overflow-x: auto; white-space: pre-wrap; margin: 10px 0; border: 1px solid #334155;
}
code, .inline {
  font-family: 'JetBrains Mono', ui-monospace, monospace;
  background: #f1f5f9; color: #0f172a; padding: 1px 6px; border-radius: 4px;
  font-size: 12.5px; border: 1px solid #e2e8f0;
}
pre code, .code-box code { background: transparent; border: none; color: inherit; padding: 0; }

/* SVGS & DIAGRAMS */
.diagram-box { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 10px; padding: 16px; margin: 14px 0; overflow-x: auto; text-align: center; }
svg { max-width: 100%; height: auto; }
.sim-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; margin: 12px 0; }
.gate-card, .sim-box { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 10px; padding: 14px; color: #0f172a; }
.gate-name { font-weight: 800; color: #1e3a8a; font-size: 15px; margin-bottom: 4px; }
.gate-formula { font-family: 'JetBrains Mono', monospace; background: #eff6ff; color: #1d4ed8; padding: 3px 8px; border-radius: 5px; display: inline-block; font-size: 12.5px; margin: 4px 0; }
.gate-desc { font-size: 13px; color: #334155; }

/* INTERACTIVE FLASHCARDS (TAB 4) */
.fc-toolbar { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 14px; }
.fc-btn { background: #ffffff; border: 1.5px solid #cbd5e1; color: #0f172a; padding: 7px 14px; border-radius: 8px; font-size: 13px; font-weight: 700; cursor: pointer; }
.fc-btn:hover { background: #eff6ff; border-color: #2563eb; color: #1d4ed8; }
.flashcard-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr)); gap: 14px; margin: 10px 0; }
.flashcard {
  background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 11px; padding: 18px;
  cursor: pointer; transition: all 0.18s; box-shadow: 0 2px 6px rgba(15,23,42,0.04);
  display: flex; flex-direction: column; gap: 8px;
}
.flashcard:hover { border-color: #2563eb; transform: translateY(-2px); box-shadow: 0 6px 14px rgba(37,99,235,0.1); }
.fc-tag { font-size: 11.5px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.4px; color: #2563eb; }
.fc-q { font-size: 14.5px; font-weight: 700; color: #0f172a; line-height: 1.45; }
.fc-ans {
  display: none; margin-top: 6px; padding: 12px 14px; border-radius: 8px;
  background: #ecfdf5; border: 1px solid #a7f3d0; color: #064e3b; font-size: 13.5px; line-height: 1.55;
}
.flashcard.revealed { border-color: #059669; background: #f8fafc; }
.flashcard.revealed .fc-ans { display: block; }
.flashcard::after { content: "👆 Bấm để xem đáp án Mark Scheme"; font-size: 11.5px; color: #64748b; font-weight: 600; margin-top: auto; }
.flashcard.revealed::after { content: "✅ Đã mở đáp án (bấm lại để ẩn)"; color: #059669; }

@media print {
  .top-nav, .nav-tabs, .fc-toolbar { display: none !important; }
  .tab-content { display: block !important; page-break-after: always; }
  .fc-ans { display: block !important; }
}
@media (max-width: 640px) {
  body { padding: 12px 10px 32px; }
  header.rev-hero { padding: 20px; }
  header.rev-hero h1 { font-size: 20px; }
  .card { padding: 16px; }
  .flashcard-grid { grid-template-columns: 1fr; }
}
'''

TAB_SCRIPT = r'''
function showTab(tabId, btn) {
  document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(el => el.classList.remove('active'));
  const target = document.getElementById(tabId);
  if (target) target.classList.add('active');
  if (btn) btn.classList.add('active');
}
function toggleFc(card) {
  card.classList.toggle('revealed');
}
function toggleAllFc(reveal) {
  document.querySelectorAll('.flashcard').forEach(el => {
    if (reveal) el.classList.add('revealed');
    else el.classList.remove('revealed');
  });
}
function toggleAcc(id) {
  const el = document.getElementById(id);
  if (el) el.style.display = (el.style.display === 'block') ? 'none' : 'block';
}
'''


def build_one_chapter(idx: int):
    ch = CHAPTERS[idx]
    cnum = ch["num"]
    src_file, bp_id, mat_id, trap_id, qa_id = SOURCE_MAP[cnum]
    src_path = os.path.join(WORKSPACE, "revisions", src_file)
    src_html = open(src_path, encoding="utf-8").read()

    # Determine pair (ch_a, ch_b) from filename e.g. Master_Revision_Chapter11_12.html -> (11, 12)
    m_pair = re.search(r"Chapter(\d+)_(\d+)\.html$", src_file)
    ch_a, ch_b = int(m_pair.group(1)), int(m_pair.group(2))

    # 1. Blueprint Tab
    blueprint_html = extract_div_by_id(src_html, bp_id)

    # Special merge for Chapter 12 (present in both 11_12 and 12_13)
    if cnum == 12:
        src12_13 = open(os.path.join(WORKSPACE, "revisions", "Master_Revision_Chapter12_13.html"), encoding="utf-8").read()
        extra_12 = extract_div_by_id(src12_13, "tab-ch12")
        if extra_12:
            blueprint_html += "\n" + extra_12

    # Wrap loose blueprint content inside a card if needed, or preserve existing .card blocks
    if '<div class="card">' not in blueprint_html:
        blueprint_html = f'<div class="card">{blueprint_html}</div>'

    # 2. Matrices & Visuals Tab
    raw_mat = extract_div_by_id(src_html, mat_id)
    matrices_html = split_blocks_by_chapter(raw_mat, cnum, ch_a, ch_b, "matrices")
    if cnum == 12:
        src12_13 = open(os.path.join(WORKSPACE, "revisions", "Master_Revision_Chapter12_13.html"), encoding="utf-8").read()
        extra_m = split_blocks_by_chapter(extract_div_by_id(src12_13, "tab-matrix"), 12, 12, 13, "matrices")
        if extra_m:
            matrices_html += f'\n<div class="card"><h2>📋 Modularity &amp; Parameter Matrix</h2>{extra_m}</div>'
    elif matrices_html.strip() and '<div class="card">' not in matrices_html:
        matrices_html = f'<div class="card"><h2>📊 Key Matrices, Formulas &amp; Visuals — Chapter {cnum:02d}</h2>\n{matrices_html}\n</div>'

    # 3. Examiner Traps & Case Studies Tab
    raw_traps = extract_div_by_id(src_html, trap_id)
    traps_html = split_blocks_by_chapter(raw_traps, cnum, ch_a, ch_b, "traps")
    if cnum == 12:
        src12_13 = open(os.path.join(WORKSPACE, "revisions", "Master_Revision_Chapter12_13.html"), encoding="utf-8").read()
        extra_t = split_blocks_by_chapter(extract_div_by_id(src12_13, "tab-cases"), 12, 12, 13, "traps")
        if extra_t:
            traps_html += f'\n<div class="card"><h2>⚖️ Modular Design Marking Cases</h2>{extra_t}</div>'
    elif traps_html.strip() and '<div class="card">' not in traps_html:
        traps_html = f'<div class="card"><h2>🚨 Examiner Traps &amp; Marking Case Studies — Chapter {cnum:02d}</h2>\n{traps_html}\n</div>'

    matrices_html, traps_html = supplement_matrices_and_traps(cnum, matrices_html, traps_html)

    # 4. Oral Flashcards & Quick Drill Tab
    flashcards_html = ""
    if qa_id:
        raw_qa = extract_div_by_id(src_html, qa_id)
        flashcards_html = split_blocks_by_chapter(raw_qa, cnum, ch_a, ch_b, "flashcards")
    fc_count = flashcards_html.count('class="flashcard"')
    if fc_count < 6:
        extra_fc = generate_flashcards_for_ch(cnum, blueprint_html, matrices_html, traps_html)
        if fc_count > 0:
            flashcards_html += "\n<h3>Supplemental Quick-Check Cards</h3>\n" + extra_fc
        else:
            flashcards_html = extra_fc
    fc_total = flashcards_html.count('class="flashcard"')
    tab4_body = f'''<div class="card">
  <div class="fc-toolbar">
    <div>
      <h2 style="border:none;margin:0;padding:0;">⚡ Oral Flashcards &amp; Quick Drill ({fc_total} thẻ)</h2>
      <div style="font-size:13px;color:#475569;">Bấm trực tiếp vào từng thẻ để tự kiểm tra phản xạ từ khóa Cambridge Mark Scheme.</div>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <button class="fc-btn" onclick="toggleAllFc(true)">👁️ Mở tất cả</button>
      <button class="fc-btn" onclick="toggleAllFc(false)">🙈 Ẩn tất cả</button>
    </div>
  </div>
  {flashcards_html}
</div>'''

    # Normalize Light Theme CSS & table-scroll across all 4 tabs
    blueprint_html = normalize_light_theme(blueprint_html)
    matrices_html = normalize_light_theme(matrices_html)
    traps_html = normalize_light_theme(traps_html)
    tab4_body = normalize_light_theme(tab4_body)

    # Cross navigation links (relative from revisions/by_chapter/)
    prev_ch = CHAPTERS[idx - 1] if idx > 0 else None
    next_ch = CHAPTERS[idx + 1] if idx + 1 < len(CHAPTERS) else None
    prev_link = f'<a class="nav-pill" href="../../{rev_filename(prev_ch)}">‹ Ch {prev_ch["num"]:02d}</a>' if prev_ch else ''
    next_link = f'<a class="nav-pill" href="../../{rev_filename(next_ch)}">Ch {next_ch["num"]:02d} ›</a>' if next_ch else ''
    review_link = f'../../{ch["review"]}'
    exam_link = f'../../{exam_filename(ch)}'

    paper_name = {
        "P1": "Paper 1 • Theory Fundamentals",
        "P2": "Paper 2 • Problem-Solving &amp; Programming",
        "P3": "Paper 3 • Advanced Theory",
        "P4": "Part 4 • Further Problem-Solving &amp; OOP",
    }[ch["paper"]]

    full_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cambridge 9618 — Chapter {cnum:02d} Revision: {ch["title"]}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
{KATEX_HEAD}
<style>
{UNIFIED_CSS}
</style>
</head>
<body>
<div class="container">
  <div class="top-nav">
    <div class="nav-links">
      <a class="nav-pill" href="../../index.html">🏠 Dashboard</a>
      <a class="nav-pill" href="{review_link}">📖 Chapter Review</a>
      <a class="nav-pill primary" href="{exam_link}">📝 Chapter {cnum:02d} Exam Bank</a>
    </div>
    <div class="nav-links">
      {prev_link}
      {next_link}
    </div>
  </div>

  <header class="rev-hero" style="background: {paper_gradient(ch["paper"])};">
    <h1>🧠 Chapter {cnum:02d} Revision: {ch["title"]}</h1>
    <div class="hero-sub">{ch["vi"]}</div>
    <div class="header-meta">
      <span class="meta-tag">Cambridge 9618 ({ch["level"]})</span>
      <span class="meta-tag">{paper_name}</span>
      <span class="meta-tag">4-Tab Unified Light Revision</span>
      <span class="meta-tag">{fc_total} Flashcards</span>
    </div>
  </header>

  <nav class="nav-tabs" role="tablist">
    <button class="tab-btn active" onclick="showTab('tab-blueprint', this)">📘 1. Core Blueprint &amp; Keywords</button>
    <button class="tab-btn" onclick="showTab('tab-matrices', this)">📊 2. Matrices, Formulas &amp; Visuals</button>
    <button class="tab-btn" onclick="showTab('tab-traps', this)">🚨 3. Examiner Traps &amp; Case Studies</button>
    <button class="tab-btn" onclick="showTab('tab-flashcards', this)">⚡ 4. Oral Flashcards ({fc_total})</button>
  </nav>

  <section id="tab-blueprint" class="tab-content active">
    {blueprint_html}
  </section>

  <section id="tab-matrices" class="tab-content">
    {matrices_html}
  </section>

  <section id="tab-traps" class="tab-content">
    {traps_html}
  </section>

  <section id="tab-flashcards" class="tab-content">
    {tab4_body}
  </section>
</div>

<script>
{KATEX_SCRIPT}
{TAB_SCRIPT}
</script>
</body>
</html>
'''
    out_path = os.path.join(WORKSPACE, rev_filename(ch))
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(full_html)
    return {
        "num": cnum,
        "file": rev_filename(ch),
        "bp_len": len(strip_tags(blueprint_html)),
        "mat_len": len(strip_tags(matrices_html)),
        "trap_len": len(strip_tags(traps_html)),
        "fc_count": fc_total,
    }


def main():
    results = []
    for idx in range(len(CHAPTERS)):
        r = build_one_chapter(idx)
        results.append(r)
        print(f"Ch {r['num']:02d} -> {os.path.basename(r['file']):52s} | bp={r['bp_len']:4d}c | mat={r['mat_len']:4d}c | trap={r['trap_len']:4d}c | fc={r['fc_count']:2d}")
    print(f"\nBuilt {len(results)} standardized Light Theme single-chapter revisions in revisions/by_chapter/.")


if __name__ == "__main__":
    main()
