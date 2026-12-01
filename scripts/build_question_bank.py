import os
import glob
import re
import json
import time
import fitz

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_DIR = os.path.join(BASE_DIR, "question paper & mark scheme")
BANK_DIR = os.path.join(BASE_DIR, "question_bank")
MD_YEAR_DIR = os.path.join(BANK_DIR, "markdown", "by_year")
MD_PAPER_DIR = os.path.join(BANK_DIR, "markdown", "by_paper")
JSON_DIR = os.path.join(BANK_DIR, "json")

PAPER_NAMES = {
    '1': 'Paper 1 Theory Fundamentals',
    '2': 'Paper 2 Fundamental Problem-Solving and Programming Skills',
    '3': 'Paper 3 Advanced Theory',
    '4': 'Paper 4 Practical'
}

PAPER_SLUGS = {
    '1': 'Paper_1_Theory_Fundamentals',
    '2': 'Paper_2_Problem_Solving_and_Programming',
    '3': 'Paper_3_Advanced_Theory',
    '4': 'Paper_4_Practical'
}

SEASON_NAMES = {
    'm': 'March',
    's': 'May/June',
    'w': 'October/November'
}

SEASON_CODES = {
    'm': 'F/M',
    's': 'M/J',
    'w': 'O/N'
}

def clean_qp_text(pdf_path):
    doc = fitz.open(pdf_path)
    pages_text = []
    for i, p in enumerate(doc):
        text = p.get_text()
        lines = text.split('\n')
        cleaned = []
        for line in lines:
            s = line.strip()
            if not s:
                continue
            if re.match(r'^©\s*UCLES\s*\d{4}', s):
                continue
            if re.match(r'^9618/\d{2}/[A-Z]/[A-Z]/\d{2}', s):
                continue
            if re.match(r'^\d{1,2}$', s) and len(s) <= 2:
                continue
            if 'Permission to reproduce items where third-party' in s:
                break
            if re.match(r'^\.{6,}$', s):
                continue
            s = re.sub(r'\.{4,}', '...', s)
            cleaned.append(s)
        if cleaned:
            pages_text.append(f"<!-- Page {i+1} -->\n" + "\n".join(cleaned))
    return "\n\n".join(pages_text)

def clean_ms_text(pdf_path):
    doc = fitz.open(pdf_path)
    pages_text = []
    for i, p in enumerate(doc):
        text = p.get_text()
        lines = text.split('\n')
        cleaned = []
        for line in lines:
            s = line.strip()
            if not s:
                continue
            if re.match(r'^©\s*UCLES\s*\d{4}', s):
                continue
            if re.match(r'^Page\s+\d+\s+of\s+\d+', s):
                continue
            if re.match(r'^9618/\d{2}', s) and len(s) < 15:
                continue
            if 'Cambridge International AS & A Level – Mark Scheme' in s:
                continue
            if 'Generic Marking Principles' in s:
                continue
            if re.match(r'^\d{1,2}$', s) and len(s) <= 2:
                continue
            cleaned.append(s)
        if cleaned:
            pages_text.append(f"<!-- Page {i+1} -->\n" + "\n".join(cleaned))
    return "\n\n".join(pages_text)

def main():
    start_time = time.time()
    print("Starting Cambridge 9618 Question Bank construction...")

    # Find all PDFs
    files = glob.glob(os.path.join(PDF_DIR, "**", "*.pdf"), recursive=True)
    print(f"Found {len(files)} total PDF files.")

    # Match QP and MS pairs
    # Ignore misplaced 2021 duplicates inside 2022 folder
    pairs = {}
    for f in files:
        fname = os.path.basename(f)
        parent_year = os.path.basename(os.path.dirname(f))
        m = re.match(r'9618_([smw])(\d{2})_(qp|ms)_(\d{2})\.pdf', fname)
        if not m:
            continue
        season, yr_short, dtype, pv = m.groups()
        correct_year = "20" + yr_short
        
        # Detect if file in 2022 is actually 2021
        if parent_year != correct_year:
            print(f"Skipping duplicate misplaced file: {f} (belongs to {correct_year})")
            continue

        key = f"9618_{season}{yr_short}_{pv}"
        if key not in pairs:
            pairs[key] = {
                'id': key,
                'year': int(correct_year),
                'year_str': correct_year,
                'season': season,
                'season_name': SEASON_NAMES.get(season, season),
                'season_code': SEASON_CODES.get(season, season.upper()),
                'paper': int(pv[0]),
                'paper_num_str': pv[0],
                'variant': int(pv[1]),
                'variant_str': pv[1],
                'paper_variant': pv,
                'paper_name': PAPER_NAMES.get(pv[0], f"Paper {pv[0]}"),
                'syllabus_code': f"9618/{pv}/{SEASON_CODES.get(season, 'X')}/{yr_short}",
                'total_marks': 75
            }
        pairs[key][dtype] = f

    print(f"Identified {len(pairs)} distinct exam pairs (QP + MS).")

    # Ensure output folders
    for y in range(2021, 2027):
        os.makedirs(os.path.join(MD_YEAR_DIR, str(y)), exist_ok=True)
    for p_slug in PAPER_SLUGS.values():
        os.makedirs(os.path.join(MD_PAPER_DIR, p_slug), exist_ok=True)
    os.makedirs(JSON_DIR, exist_ok=True)

    master_records = []
    paper_buckets = {'1': [], '2': [], '3': [], '4': []}

    for idx, (key, info) in enumerate(sorted(pairs.items(), key=lambda x: (x[1]['year'], x[1]['paper'], x[1]['season'], x[1]['variant'])), 1):
        qp_file = info.get('qp')
        ms_file = info.get('ms')

        if not qp_file or not ms_file:
            print(f"Warning: Incomplete pair for {key}: qp={bool(qp_file)}, ms={bool(ms_file)}")
            continue

        # Extract text
        qp_text = clean_qp_text(qp_file)
        ms_text = clean_ms_text(ms_file)

        info['qp_pdf_rel'] = os.path.relpath(qp_file, BASE_DIR)
        info['ms_pdf_rel'] = os.path.relpath(ms_file, BASE_DIR)
        info['qp_content'] = qp_text
        info['ms_content'] = ms_text

        # 1. Generate Markdown content
        md_title = f"{info['syllabus_code']} ({info['season_name']} {info['year_str']}) - {info['paper_name']}"
        md_content = f"""# 📚 Cambridge International AS & A Level Computer Science (9618)
## {md_title}

| Thông tin (Metadata) | Chi tiết |
| :--- | :--- |
| **Syllabus Code** | `{info['syllabus_code']}` |
| **Năm & Kỳ thi** | {info['year_str']} — {info['season_name']} ({info['season'].upper()}) |
| **Hợp phần** | {info['paper_name']} |
| **Variant** | {info['variant_str']} (Mã đề: `{info['paper_variant']}`) |
| **Tổng điểm chuẩn** | {info['total_marks']} Marks |
| **File PDF Đề gốc** | [{os.path.basename(qp_file)}](../../../{info['qp_pdf_rel']}) |
| **File PDF Barem gốc** | [{os.path.basename(ms_file)}](../../../{info['ms_pdf_rel']}) |

---

## 📑 Mục Lục Nhanh
- [📝 PHẦN 1: NỘI DUNG ĐỀ THI (QUESTION PAPER)](#-phần-1-nội-dung-đề-thi-question-paper)
- [🎯 PHẦN 2: BAREM CHẤM ĐIỂM CHI TIẾT (MARK SCHEME)](#-phần-2-barem-chấm-điểm-chi-tiết-mark-scheme)
- [💡 HƯỚNG DẪN DÙNG PROMPT TẠO ĐỀ](#-hướng-dẫn-dùng-prompt-tạo-đề-từ-tài-liệu-này)

---

## 📝 PHẦN 1: NỘI DUNG ĐỀ THI (QUESTION PAPER)

> *Lưu ý: Các dòng chấm trống (`.....`) để học sinh điền bài đã được tinh giản để tối ưu đọc nhanh và copy vào Prompt AI.*

```text
{qp_text}
```

---

## 🎯 PHẦN 2: BAREM CHẤM ĐIỂM CHI TIẾT (MARK SCHEME)

> *Nguyên tắc chấm Cambridge: `//` biểu thị câu trả lời tương đương được chấp nhận; các gạch đầu dòng tương ứng với các ý phân bổ điểm.*

```text
{ms_text}
```

---

## 💡 HƯỚNG DẪN DÙNG PROMPT TẠO ĐỀ TỪ TÀI LIỆU NÀY
Bạn có thể copy trực tiếp một phần câu hỏi ở **Phần 1** và đáp án ở **Phần 2** vào mô hình AI (Antigravity / Claude / ChatGPT) cùng câu lệnh sau:

```markdown
Bạn là chuyên gia khảo thí Cambridge International AS & A Level Computer Science (9618).
Dưới đây là một câu hỏi trích từ đề thi chính thức ({info['syllabus_code']}) kèm Mark Scheme chuẩn:

[DÁN CÂU HỎI & MARK SCHEME VÀO ĐÂY]

YÊU CẦU:
1. Tạo 1 câu hỏi mới hoàn toàn tương đương về độ khó, cùng thuộc chủ đề và cùng số điểm.
2. Giữ nguyên cấu trúc phân bổ điểm (ví dụ: 1 mark for naming, 1 mark per description to max 2).
3. Cung cấp Mark Scheme chi tiết với các từ khóa chấp nhận được (//) đúng văn phong Cambridge 9618.
```
"""

        # Save Markdown in by_year
        year_md_path = os.path.join(MD_YEAR_DIR, info['year_str'], f"{key}.md")
        with open(year_md_path, 'w', encoding='utf-8') as f_out:
            f_out.write(md_content)

        # Save Markdown in by_paper
        paper_folder = PAPER_SLUGS[info['paper_num_str']]
        paper_md_path = os.path.join(MD_PAPER_DIR, paper_folder, f"{key}.md")
        with open(paper_md_path, 'w', encoding='utf-8') as f_out:
            f_out.write(md_content)

        # Save to Master JSON records
        record = {
            'id': key,
            'year': info['year'],
            'year_str': info['year_str'],
            'season': info['season'],
            'season_name': info['season_name'],
            'paper': info['paper'],
            'variant': info['variant'],
            'paper_variant': info['paper_variant'],
            'paper_name': info['paper_name'],
            'syllabus_code': info['syllabus_code'],
            'total_marks': info['total_marks'],
            'qp_pdf': info['qp_pdf_rel'],
            'ms_pdf': info['ms_pdf_rel'],
            'md_by_year_path': os.path.relpath(year_md_path, BASE_DIR),
            'md_by_paper_path': os.path.relpath(paper_md_path, BASE_DIR),
            'qp_content': qp_text,
            'ms_content': ms_text
        }
        master_records.append(record)
        paper_buckets[info['paper_num_str']].append(record)

        if idx % 20 == 0 or idx == len(pairs):
            print(f"Processed [{idx}/{len(pairs)}] pairs...")

    # Write Master JSON
    master_json_path = os.path.join(JSON_DIR, "question_bank_master.json")
    with open(master_json_path, 'w', encoding='utf-8') as f_out:
        json.dump(master_records, f_out, ensure_ascii=False, indent=2)
    print(f"Saved master JSON ({len(master_records)} papers) to: {master_json_path}")

    # Write Paper-specific JSONs
    for p_num, p_slug in [('1', 'paper1_theory_fundamentals.json'),
                          ('2', 'paper2_problem_solving_programming.json'),
                          ('3', 'paper3_advanced_theory.json'),
                          ('4', 'paper4_practical.json')]:
        sub_json_path = os.path.join(JSON_DIR, p_slug)
        with open(sub_json_path, 'w', encoding='utf-8') as f_out:
            json.dump(paper_buckets[p_num], f_out, ensure_ascii=False, indent=2)
        print(f"Saved {p_slug} ({len(paper_buckets[p_num])} papers)")

    # Build Master INDEX.md
    index_md_path = os.path.join(BANK_DIR, "INDEX.md")
    with open(index_md_path, 'w', encoding='utf-8') as f_out:
        f_out.write(f"""# 🗂️ CAMBRIDGE 9618 QUESTION BANK MASTER INDEX
**Tổng số đề đã số hóa:** {len(master_records)} bộ đề hoàn chỉnh (gồm 118 Question Papers + 118 Mark Schemes từ 2021 đến 2026).

---

## 📊 Thống Kê Tổng Quan Theo Paper & Năm
| Hợp phần (Paper) | Tên môn | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Tổng số đề |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Paper 1** | Theory Fundamentals | 6 | 3 | 6 | 6 | 6 | 3 | **30 đề** |
| **Paper 2** | Problem-Solving & Programming | 6 | 3 | 6 | 6 | 6 | 3 | **30 đề** |
| **Paper 3** | Advanced Theory | 5 | 3 | 6 | 6 | 6 | 3 | **29 đề** |
| **Paper 4** | Practical | 5 | 3 | 6 | 6 | 6 | 3 | **29 đề** |
| **Tổng cộng** | | **22** | **12** | **24** | **24** | **24** | **12** | **118 bộ** |

---

## 📑 Danh Sách Chi Tiết Toàn Bộ 118 Đề Thi
| Năm | Mã đề (Code) | Hợp phần | Kỳ thi | Link Markdown | Link Đề PDF | Link Barem PDF |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- |
""")
        for item in master_records:
            f_out.write(f"| {item['year']} | `{item['syllabus_code']}` | {item['paper_name']} | {item['season_name']} | [{item['id']}.md]({item['md_by_year_path']}) | [PDF QP]({item['qp_pdf']}) | [PDF MS]({item['ms_pdf']}) |\n")

    elapsed = time.time() - start_time
    print(f"✅ Cambridge 9618 Question Bank successfully built in {elapsed:.2f} seconds!")

if __name__ == '__main__':
    main()
