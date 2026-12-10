import json
import os
import sys
import unicodedata
import urllib.parse

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from chapters_meta import CHAPTERS, rev_filename, exam_filename


def find_actual_file(rel_path: str) -> str:
    """Find file handling NFC/NFD differences on macOS."""
    full = os.path.join(WORKSPACE, rel_path)
    if os.path.exists(full):
        return rel_path
    parts = rel_path.split("/")
    cur = WORKSPACE
    matched_parts = []
    for part in parts:
        target_nfc = unicodedata.normalize("NFC", part)
        found = None
        for entry in os.listdir(cur):
            if unicodedata.normalize("NFC", entry) == target_nfc:
                found = entry
                break
        if not found:
            raise FileNotFoundError(f"Missing file: {rel_path} (failed at {part})")
        matched_parts.append(found)
        cur = os.path.join(cur, found)
    return "/".join(matched_parts)


def url_for(rel_path: str) -> str:
    """Verify file exists and return clean URL-encoded relative path (NFC for GitHub Pages)."""
    actual = find_actual_file(rel_path)
    nfc_path = unicodedata.normalize("NFC", actual)
    return "/".join(urllib.parse.quote(seg) for seg in nfc_path.split("/"))


# Collect all past papers dynamically
qp_root = os.path.join(WORKSPACE, "question paper & mark scheme")
past_papers = {}
for yr in sorted(os.listdir(qp_root)):
    yp = os.path.join(qp_root, yr)
    if os.path.isdir(yp):
        past_papers[yr] = sorted([f for f in os.listdir(yp) if f.endswith(".pdf")])

chapter_reviews = [
    {"ch": "Ch 01", "num": 1, "paper": "P1", "level": "AS Level", "score": "93% (A*)", "title": "Information Representation", "vi": "Biểu diễn thông tin: Nhị phân, Bù 2, Hex, BCD, Âm thanh (Nyquist) & Đồ họa Bitmap/Vector", "href": url_for("chapter_reviews/Chapter1_Review_Information_Representation.html"), "pdf": url_for("book/chapter1.pdf")},
    {"ch": "Ch 02", "num": 2, "paper": "P1", "level": "AS Level", "score": "93% (A*)", "title": "Communication & Internet Technologies", "vi": "Mạng máy tính, Topologies, CSMA/CD, IPv4/IPv6, Subnetting, Routing & Hệ thống DNS", "href": url_for("chapter_reviews/Chapter2_Review_Communication_and_Internet.html"), "pdf": url_for("book/chapter2.pdf")},
    {"ch": "Ch 03", "num": 3, "paper": "P1", "level": "AS Level", "score": "96% (A*)", "title": "Hardware & Storage Devices", "vi": "Hệ thống nhúng, SRAM vs DRAM, ROM/EPROM/EEPROM, HDD, SSD NAND Flash, Đĩa quang & Cảm biến", "href": url_for("chapter_reviews/Chapter3_Review_Hardware_and_Storage.html"), "pdf": url_for("book/chapter3.pdf")},
    {"ch": "Ch 04", "num": 4, "paper": "P1", "level": "AS Level", "score": "96% (A*)", "title": "Logic Gates & Logic Circuits", "vi": "6 cổng Logic cơ bản (AND, OR, NOT, NAND, NOR, XOR), Bảng chân trị 8 hàng & Biểu thức Boolean", "href": url_for("chapter_reviews/Chapter4_Review_Logic_Gates_and_Circuits.html"), "pdf": url_for("book/chapter4.pdf")},
    {"ch": "Ch 05", "num": 5, "paper": "P1", "level": "AS Level", "score": "90% (A*)", "title": "Processor Fundamentals", "vi": "Kiến trúc Von Neumann, Thanh ghi (PC, MAR, MDR, CIR, ACC, IX, SR), Chu kỳ F-E (RTN) & Ngắt ISR", "href": url_for("chapter_reviews/Chapter5_Review_Processor_Fundamentals.html"), "pdf": url_for("book/chapter5.pdf")},
    {"ch": "Ch 06", "num": 6, "paper": "P1", "level": "AS Level", "score": "90% (A*)", "title": "Assembly Language Programming", "vi": "Two-Pass Assembler, 5 chế độ định địa chỉ (LDM, LDD, LDI, LDX, LDR), Bit Masking & Dịch bit", "href": url_for("chapter_reviews/Chapter6_Review_Assembly_Language.html"), "pdf": url_for("book/chapter6.pdf")},
    {"ch": "Ch 07", "num": 7, "paper": "P1", "level": "AS Level", "score": "96% (A*)", "title": "System Software", "vi": "Chức năng Hệ điều hành OS, Utility Software (Defragmenter, Backup), Thư viện DLL & Trình dịch", "href": url_for("chapter_reviews/Chapter7_Review_System_Software.html"), "pdf": url_for("book/chapter8.pdf")},
    {"ch": "Ch 08", "num": 8, "paper": "P1", "level": "AS Level", "score": "96% (A*)", "title": "Data Security, Privacy & Integrity", "vi": "Mối đe dọa mạng, Firewall, Mã hóa, Xác thực sinh trắc học, Parity Check/Block & Checksum", "href": url_for("chapter_reviews/Chapter8_Review_Data_Security.html"), "pdf": url_for("book/chapter9.pdf")},
    {"ch": "Ch 09", "num": 9, "paper": "P1", "level": "AS Level", "score": "72% (B)", "title": "Ethics and Ownership", "vi": "Đạo đức nghề nghiệp IEEE/ACM, Bản quyền phần mềm, 4 loại Giấy phép (Commercial, Open Source, Shareware, Freeware) & AI", "href": url_for("chapter_reviews/Chapter9_Review_Ethics_and_Ownership.html"), "pdf": url_for("book/chapter10.pdf")},
    {"ch": "Ch 10", "num": 10, "paper": "P1", "level": "AS Level", "score": "100% SQL", "title": "Database & Data Modelling", "vi": "CSDL quan hệ, Thực thể ER, Chuẩn hóa 1NF–3NF, Data Dictionary, Ngôn ngữ SQL DDL & DML", "href": url_for("chapter_reviews/Chapter10_Review_Database_and_Data_Modelling.html"), "pdf": url_for("book/chapter11.pdf")},
    {"ch": "Ch 11", "num": 11, "paper": "P2", "level": "AS Level", "score": "100% (A*)", "title": "Algorithm Design & Problem-Solving (Part 1)", "vi": "Tư duy máy tính, Trừu tượng hóa (Abstraction), Phân rã bài toán (Decomposition), Lưu đồ & Pseudocode", "href": url_for("chapter_reviews/Chapter11_Review_Algorithm_Design.html"), "pdf": url_for("book/chapter12.pdf")},
    {"ch": "Ch 12", "num": 12, "paper": "P2", "level": "AS Level", "score": "100% (A*)", "title": "Stepwise Refinement, Trace Tables & Modular Design", "vi": "Làm mịn từng bước, ISO Flowcharts, Structure Charts, Trace Table, Procedures vs Functions & BYVAL vs BYREF", "href": url_for("chapter_reviews/Chapter12_Review_Modular_Design.html"), "pdf": url_for("book/chapter12.pdf")},
    {"ch": "Ch 13", "num": 13, "paper": "P2", "level": "AS Level", "score": "100% (A*)", "title": "Data Types and Structures", "vi": "Bản ghi TYPE...ENDTYPE, Mảng 1D & 2D, Xử lý tệp văn bản tuần tự & Cấu trúc trừu tượng Stack, Queue, Linked List", "href": url_for("chapter_reviews/Chapter13_Review_Data_Structures.html"), "pdf": url_for("book/chapter13.pdf")},
    {"ch": "Ch 14", "num": 14, "paper": "P2", "level": "AS Level", "score": "77% (A)", "title": "Programming & Built-in Functions", "vi": "Toán tử DIV/MOD, Hàm xử lý chuỗi chuẩn Cambridge (LEFT, RIGHT, MID, LENGTH, LCASE, CHR, ASC) & Cấu trúc lặp", "href": url_for("chapter_reviews/Chapter14_Review_Programming.html"), "pdf": url_for("book/chapter14.pdf")},
    {"ch": "Ch 15", "num": 15, "paper": "P2", "level": "AS Level", "score": "77% (A)", "title": "Software Development (PDLC & Testing)", "vi": "Vòng đời PDLC (Waterfall, Iterative, RAD), 3 loại lỗi, White/Black-box Testing, Test Data & 3 dạng Bảo trì", "href": url_for("chapter_reviews/Chapter15_Review_Software_Development.html"), "pdf": url_for("book/chapter15.pdf")},
    {"ch": "Ch 16", "num": 16, "paper": "P3", "level": "A Level", "score": "88% (A*)", "title": "Advanced Data Representation", "vi": "Kiểu dữ liệu tự định nghĩa (Enum, Pointer, Set, Record), Tổ chức File (Serial, Sequential, Random/Hash) & Số thực dấu phẩy động 2's Comp", "href": url_for("chapter_reviews/Chapter16_Review_Data_Representation.html"), "pdf": url_for("book/chapter16.pdf")},
    {"ch": "Ch 17", "num": 17, "paper": "P3", "level": "A Level", "score": "88% (A*)", "title": "Advanced Communication & Internet", "vi": "Circuit vs Packet Switching, Chồng giao thức 4 tầng TCP/IP, Encapsulation, HTTP/SMTP/POP3/IMAP & P2P BitTorrent", "href": url_for("chapter_reviews/Chapter17_Review_Communication_and_Internet.html"), "pdf": url_for("book/chapter17.pdf")},
    {"ch": "Ch 18", "num": 18, "paper": "P3", "level": "A Level", "score": "70% (B)", "title": "Hardware & Virtual Machines", "vi": "Control Unit, Kiến trúc RISC vs CISC, Kỹ thuật ống dẫn 5 tầng Pipelining & Hazards, Phân loại Flynn (SIMD/MIMD) & Máy ảo VM", "href": url_for("chapter_reviews/Chapter18_Review_Hardware_and_Virtual_Machines.html"), "pdf": url_for("book/chapter18.pdf")},
    {"ch": "Ch 19", "num": 19, "paper": "P3", "level": "A Level", "score": "70% (B)", "title": "Logic Circuits & Boolean Algebra", "vi": "Mạch cộng Half/Full Adder, Mạch tuần tự SR & JK Flip-Flops, Định luật De Morgan & Rút gọn Bìa Karnaugh (K-Maps)", "href": url_for("chapter_reviews/Chapter19_Review_Logic_Circuits_and_Boolean_Algebra.html"), "pdf": url_for("book/chapter19.pdf")},
    {"ch": "Ch 20", "num": 20, "paper": "P3", "level": "A Level", "score": "90.7% (A*)", "title": "Advanced System Software (OS & Translation)", "vi": "5 trạng thái tiến trình & PCB, Lập lịch CPU, Paging vs Segmentation, Thrashing, 6 bước Biên dịch, BNF & Biểu thức RPN / Stack", "href": url_for("chapter_reviews/Chapter20_Review_System_Software.html"), "pdf": url_for("book/chapter20.pdf")},
    {"ch": "Ch 21", "num": 21, "paper": "P3", "level": "A Level", "score": "90.7% (A*)", "title": "Cryptography & Network Security", "vi": "Mã hóa đối xứng vs bất đối xứng, Chữ ký số Digital Signature, Chứng chỉ số PKI, Giao thức bắt tay SSL/TLS & Lượng tử QKD", "href": url_for("chapter_reviews/Chapter21_Review_Security.html"), "pdf": url_for("book/chapter21.pdf")},
    {"ch": "Ch 22", "num": 22, "paper": "P3", "level": "A Level", "score": "76% (A)", "title": "Artificial Intelligence (AI & Neural Networks)", "vi": "Tìm kiếm đồ thị Dijkstra vs A* (Admissible Heuristic), Học máy Supervised/Unsupervised/RL, Mạng ANN & Lan truyền ngược Backpropagation", "href": url_for("chapter_reviews/Chapter22_Review_Artificial_Intelligence.html"), "pdf": url_for("book/chapter22.pdf")},
    {"ch": "Ch 23", "num": 23, "paper": "P3", "level": "A Level", "score": "76% (A)", "title": "Algorithms & Abstract Data Types (ADTs)", "vi": "Linear/Binary Search, Bubble/Insertion Sort, Cài đặt Linked List (FreeListPtr), Cây BST, Hash Table, Đồ thị & Độ phức tạp Big O", "href": url_for("chapter_reviews/Chapter23_Review_Algorithms.html"), "pdf": url_for("book/chapter23.pdf")},
    {"ch": "Ch 24", "num": 24, "paper": "P4", "level": "A Level", "score": "76% (A)", "title": "Recursion (Đệ Quy)", "vi": "Base case, General case, Winding & Unwinding trên Call Stack (Stack Frames), Đệ quy đuôi (Tail Recursion) & Recursion vs Iteration", "href": url_for("chapter_reviews/Chapter24_Review_Recursion.html"), "pdf": url_for("book/chapter24.pdf")},
    {"ch": "Ch 25", "num": 25, "paper": "P4", "level": "A Level", "score": "76% (A)", "title": "Programming Paradigms", "vi": "Lập trình mệnh lệnh (Imperative), Hướng đối tượng OOP (Encapsulation, Inheritance, Polymorphism, Containment) & Khai báo (Prolog)", "href": url_for("chapter_reviews/Chapter25_Review_Programming_Paradigms.html"), "pdf": url_for("book/chapter25.pdf")},
    {"ch": "Ch 26", "num": 26, "paper": "P4", "level": "A Level", "score": "Mới bàn giao", "title": "File Processing & Exception Handling", "vi": "Records TYPE...ENDTYPE, Serial/Sequential/Random-Access Files (SEEK, GETRECORD, PUTRECORD), Python pickle & TRY...EXCEPT...FINALLY", "href": url_for("chapter_reviews/Chapter26_Review_File_Processing_and_Exception_Handling.html"), "pdf": url_for("book/chapter26.pdf")},
    {"ch": "Ch 27", "num": 27, "paper": "P4", "level": "A Level", "score": "Sẵn sàng", "title": "Object-Oriented Programming (OOP)", "vi": "Encapsulation, UML Class Diagrams, Inheritance (IS-A), Polymorphism & Overriding, Garbage Collection & Containment (HAS-A)", "href": url_for("chapter_reviews/Chapter27_Review_Object_Oriented_Programming.html"), "pdf": url_for("book/chapter27.pdf")},
    {"ch": "Ch 28", "num": 28, "paper": "P4", "level": "A Level", "score": "Mới hoàn thành", "title": "Low-Level Programming (Assembly Language)", "vi": "Tập lệnh 9618, Symbolic vs Relative/Indirect/Indexed Addressing, dịch IF/Loop sang Assembly, Hàng đợi/Stack & Bit Masking", "href": url_for("chapter_reviews/Chapter28_Review_Low_Level_Programming.html"), "pdf": url_for("book/chapter28.pdf")},
    {"ch": "Ch 29", "num": 29, "paper": "P4", "level": "A Level", "score": "Mới hoàn thành", "title": "Declarative Programming (Logic & Prolog)", "vi": "Knowledge Base (Facts & Rules), Arity, Anonymous _, Instantiation, Backtracking (Call/Creep/Exit/Redo/Fail), Đệ quy & Lists [H|T]", "href": url_for("chapter_reviews/Chapter29_Review_Declarative_Programming.html"), "pdf": url_for("book/chapter29.pdf")},
]

# Load per-chapter Question Bank stats
qb_stats_path = os.path.join(WORKSPACE, "question_bank", "json", "questions_by_chapter.json")
with open(qb_stats_path, encoding="utf-8") as f:
    qb_stats = json.load(f)

revisions = []
for ch in CHAPTERS:
    revisions.append({
        "ch": f"Ch {ch['num']:02d}",
        "num": ch["num"],
        "paper": ch["paper"],
        "level": ch["level"],
        "tag": f"Ch {ch['num']:02d} • {ch['paper']}",
        "title": f"Chapter {ch['num']:02d} Revision: {ch['title']}",
        "desc": ch["vi"],
        "href": url_for(rev_filename(ch)),
        "exam_href": url_for(exam_filename(ch)),
        "review_href": url_for(ch["review"]),
        "format": "4-Tab Light",
    })

chapter_exams = []
for ch in CHAPTERS:
    st = qb_stats.get(str(ch["num"]), {"count": 0, "marks": 0, "years": []})
    chapter_exams.append({
        "ch": f"Ch {ch['num']:02d}",
        "num": ch["num"],
        "paper": ch["paper"],
        "level": ch["level"],
        "code": f"QB-CH{ch['num']:02d}",
        "title": f"Chapter {ch['num']:02d} Exam Bank: {ch['title']}",
        "desc": ch["vi"],
        "q_count": st["count"],
        "marks": f"{st['marks']} Marks",
        "q_label": f"{st['count']} câu (2021–2026)",
        "href": url_for(exam_filename(ch)),
        "rev_href": url_for(rev_filename(ch)),
        "review_href": url_for(ch["review"]),
    })

labs = [
    # Interactive Simulators (4)
    {"cat": "sim", "paper": "P1", "tag": "SQL Sandbox", "title": "SQL DDL & DML Master Guide + Live SQL Sandbox", "desc": "Phân biệt DDL/DML, CREATE/ALTER, SELECT/GROUP BY/INNER JOIN kèm trình giả lập chạy thử SQL trực tiếp.", "href": url_for("practice/Cambridge_9618_SQL_DDL_DML_Master_Guide.html"), "format": "SQL Simulator"},
    {"cat": "sim", "paper": "P1", "tag": "CPU & RAM Simulator", "title": "Assembly Language & Trace Table Simulator", "desc": "Mô phỏng trực quan CPU/RAM chạy từng dòng lệnh LDM, LDD, LDI, LDX, CMI và hướng dẫn điền Trace Table.", "href": url_for("practice/Cambridge_9618_Assembly_Trace_Table_Master_Guide.html"), "format": "CPU Simulator"},
    {"cat": "sim", "paper": "P2", "tag": "Structure Charts", "title": "Structure Charts Master Guide & Vector Visualizer", "desc": "Chuẩn hóa 5 ký hiệu Structure Chart (Open/Solid Circle, Selection diamond, Loop arc) và chuyển đổi sang code.", "href": url_for("practice/Cambridge_9618_Structure_Charts_Master_Guide.html"), "format": "Interactive Sim"},
    {"cat": "sim", "paper": "P2", "tag": "Pseudocode vs Python", "title": "Pseudocode Master Syntax Guide & Live Drills", "desc": "Đối chiếu song song cú pháp Cambridge Pseudocode và Python, phân tích bẫy cú pháp và bài tập tương tác.", "href": url_for("practice/Cambridge_9618_Pseudocode_Master_Syntax_Guide.html"), "format": "Interactive Lab"},

    # Homework & Targeted Drills (5)
    {"cat": "homework", "paper": "P4", "tag": "Paper 4 • 29 Đề", "title": "Kho Đề Code Python Paper 4 (29 Đề • 87 Câu 2021–2026)", "desc": "Toàn bộ 29 đề thi lập trình Python Cambridge 9618 Paper 4 (87 câu OOP, ADTs, Recursion, Files, Search/Sort) kèm editor viết code và 100% đáp án Python Mark Scheme.", "href": url_for("python/paper4_practice_bank.html"), "format": "Paper 4 Practical"},
    {"cat": "homework", "paper": "P4", "tag": "SGK Ch 14–27", "title": "Bài Tập Code Python Theo SGK (44 Mục Ch 14–27)", "desc": "Toàn bộ 44 bài thực hành & Exam-style Questions lập trình Python trích từ SGK Hodder (Ch 14, 23, 24, 26, 27) kèm link PDF SGK, Review & IDE trực tiếp.", "href": url_for("python/textbook_python_tasks.html"), "format": "Textbook Coding"},
    {"cat": "homework", "paper": "P1", "tag": "10 SQL Drills", "title": "10 Bài Luyện SQL Thực Chiến (5 DDL & 5 DML)", "desc": "10 bài tập viết câu lệnh SQL chấm tự động theo từng keyword của đáp án Cambridge Mark Scheme.", "href": url_for("practice/Cambridge_9618_SQL_10_Master_Drills.html"), "format": "Practice Drills"},
    {"cat": "homework", "paper": "P1", "tag": "Assembly Workout", "title": "Special Thematic Workout: Assembly & Trace Tables", "desc": "Bài tập chuyên đề Assembly Language & Trace Table 60 Marks (kèm báo cáo chấm chi tiết 32.5/60).", "href": url_for("exam/Master_Exam_Assembly_and_Trace_Tables_Special_Workout.html"), "format": "Thematic Homework"},
    {"cat": "homework", "paper": "P4", "tag": "Python Hub", "title": "Python Practical Learning Hub (Full Paper 4 & SGK)", "desc": "Cổng tổng hợp thực hành Python Paper 4 & SGK: kết nối Kho 29 đề 9618/4x, 44 bài SGK, Cheatsheet, Day 1 & starter/solution .py.", "href": url_for("python/index.html"), "format": "Python Coding Hub"},

    # Flashcards & Barem Rules (3)
    {"cat": "flashcard", "paper": "ALL", "tag": "Keywords Quiz", "title": "Master Flashcard & Mark Scheme Quiz System", "desc": "Hệ thống thẻ lật thông minh rèn phản xạ từ khóa ăn điểm tuyệt đối theo barem chấm thi Cambridge.", "href": url_for("CAMBRIDGE_9618_FLASHCARD_QUIZ_SYSTEM.html"), "format": "Flashcard App"},
    {"cat": "flashcard", "paper": "P1", "tag": "Oral Quiz P1", "title": "Bộ Câu Hỏi Kiểm Tra Miệng & Flashcards Paper 1", "desc": "Hệ thống câu hỏi vấn đáp lý thuyết thuần túy bám sát từng dòng Mark Scheme Cambridge các năm.", "href": url_for("practice/Cambridge_9618_Paper1_Theory_QnA_Flashcards.html"), "format": "Interactive Quiz"},
    {"cat": "flashcard", "paper": "ALL", "tag": "Barem Keywords", "title": "Cẩm Nang Bí Kíp Từ Khóa Barem Cambridge 9618", "desc": "Tổng hợp các từ khóa bắt buộc phải có (Required Keywords) và từ cấm dùng (Banned Vague Words) khi làm bài.", "href": url_for("CAMBRIDGE_9618_STUDENT_MARK_SCHEME_GUIDE.html"), "format": "Barem Guide"},

    # Full-Paper Master Guides & Playbooks (5)
    {"cat": "guide", "paper": "P4", "tag": "Ch 26–27 Playbook", "title": "Thần Chú & Dàn Ý Tư Duy Giải Đề (Chapters 26 & 27)", "desc": "Playbook tư duy giải nhanh File Processing, Exception Handling & OOP kèm 10 câu thần chú ăn trọn Mark Scheme.", "href": url_for("revisions/Chapter26_27_Exam_Playbook_ThanChu_TuDuy.html"), "format": "Exam Playbook"},
    {"cat": "guide", "paper": "P3", "tag": "Paper 3 Full Guide", "title": "Paper 3 Advanced Theory — Master Revision Guide", "desc": "Đại cẩm nang tổng hợp xuyên suốt toàn bộ chương trình A Level Paper 3 (Chapters 16–23) trước kỳ thi.", "href": url_for("revisions/Master_Revision_Paper3_Advanced_Theory.html"), "format": "Master Guide"},
    {"cat": "guide", "paper": "P1", "tag": "Paper 1 Master", "title": "Cẩm Nang Ôn Tập Toàn Diện Paper 1 (Ch 1–11)", "desc": "Tổng hợp trọn bộ lý thuyết cốt lõi Paper 1 thiết kế chuyên biệt bằng Tiếng Việt dễ tra cứu nhanh.", "href": url_for("practice/Cambridge_9618_Paper1_Master_Summary.html"), "format": "Master Summary"},
    {"cat": "guide", "paper": "P2", "tag": "Paper 2 Master (VN/EN)", "title": "Cẩm Nang Toàn Diện Paper 2 (Tiếng Việt & English)", "desc": "Flowcharts SVG, PDLC, Testing, Structure Charts và 8 khung Pseudocode (có bản EN chuẩn học thuật).", "href": url_for("practice/Cambridge_9618_Paper2_Master_Summary.html"), "href2": url_for("practice/Cambridge_9618_Paper2_Master_Summary_EN.html"), "format": "Master Summary"},
    {"cat": "guide", "paper": "P1", "tag": "PDF Print Ch 1–2", "title": "Tài Liệu In Ấn Revision PDF Chương 1 & Chương 2", "desc": "Bản PDF ôn tập và đáp án chi tiết cho Chapter 1 (Information Rep) & Chapter 2 (Networking).", "href": url_for("revisions/AS_Level_9618_Chapter1_Revision_and_Answers.pdf"), "href2": url_for("revisions/AS_Level_9618_Chapter2_Revision_and_Answers.pdf"), "format": "PDF Print"},
]

exams = [
    {"cat": "chapter", "paper": "P1", "code": "MAS-CH01-02", "title": "Master Exam: Chapters 1 & 2 (Information Rep & Networks)", "marks": "85 Marks", "time": "90 phút", "status": "graded", "score": "79 / 85 (93%)", "grade": "A*", "date": "30/08/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter1_2.html"), "report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Submission_Ch1_2_2026-08-30.txt")},
    {"cat": "chapter", "paper": "P1", "code": "MAS-CH03-04", "title": "Master Exam: Chapters 3 & 4 (Hardware & Logic Circuits)", "marks": "50 Marks", "time": "60 phút", "status": "graded", "score": "48 / 50 (96%)", "grade": "A*", "date": "29/08/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter3_4.html"), "report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch3_4_2026-08-29.txt")},
    {"cat": "chapter", "paper": "P1", "code": "MAS-CH05-06", "title": "Master Exam: Chapters 5 & 6 (Processor & Assembly)", "marks": "50 Marks", "time": "60 phút", "status": "graded", "score": "45 / 50 (90%)", "grade": "A*", "date": "02/09/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter5_6.html"), "report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch5_6_2026-09-02.txt")},
    {"cat": "chapter", "paper": "P1", "code": "MAS-CH07-08", "title": "Master Exam: Chapters 7, 8 & 9 (OS & Data Security)", "marks": "50 Marks", "time": "60 phút", "status": "graded", "score": "48 / 50 (96%)", "grade": "A*", "date": "06/09/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter7_8.html"), "report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch7_8_2026-09-06.txt")},
    {"cat": "chapter", "paper": "P1", "code": "MAS-CH09-10", "title": "Master Exam: Chapters 9 & 10 (Ethics & SQL Databases)", "marks": "50 Marks", "time": "60 phút", "status": "graded", "score": "36 / 50 (72%)", "grade": "B", "date": "07/09/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter9_10.html"), "report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch9_10_2026-09-07.txt")},
    {"cat": "chapter", "paper": "P2", "code": "MAS-CH11-12", "title": "Master Exam: Chapters 11 & 12 (Algorithm Design)", "marks": "50 Marks", "time": "60 phút", "status": "ready", "score": "Ôn luyện", "grade": "--", "date": "2024–2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter11_12.html"), "report": None},
    {"cat": "chapter", "paper": "P2", "code": "MAS-CH12-13", "title": "Master Exam: Chapters 12 & 13 (Subroutines, Arrays & ADTs)", "marks": "50 Marks", "time": "60 phút", "status": "graded", "score": "50 / 50 (100%)", "grade": "A*", "date": "14/09/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter12_13.html"), "report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch12_13_2026-09-14.txt")},
    {"cat": "chapter", "paper": "P2", "code": "MAS-CH14-15", "title": "Master Exam: Chapters 14 & 15 (Programming & PDLC)", "marks": "50 Marks", "time": "60 phút", "status": "graded", "score": "38.5 / 50 (77%)", "grade": "A", "date": "14/09/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter14_15.html"), "report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch14_15_2026-09-14.txt")},
    {"cat": "chapter", "paper": "P3", "code": "MAS-CH16-17", "title": "Master Exam Paper 3: Chapters 16 & 17 (Floating-Point & TCP/IP)", "marks": "50 Marks", "time": "75 phút", "status": "graded", "score": "44 / 50 (88%)", "grade": "A*", "date": "23/11/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter16_17.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch16_17_2026-11-23_Graded_Report.html")},
    {"cat": "chapter", "paper": "P3", "code": "MAS-CH18-19", "title": "Master Exam Paper 3: Chapters 18 & 19 (RISC/CISC & Boolean/K-Map)", "marks": "50 Marks", "time": "75 phút", "status": "graded", "score": "35 / 50 (70%)", "grade": "B", "date": "25/11/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter18_19.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch18_19_2026-11-25_Graded_Report.html")},
    {"cat": "chapter", "paper": "P3", "code": "MAS-CH20-21", "title": "Master Exam Paper 3: Chapters 20 & 21 (OS, RPN, PKI & Quantum QKD)", "marks": "75 Marks", "time": "90 phút", "status": "graded", "score": "68 / 75 (90.7%)", "grade": "A*", "date": "29/11/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter20_21.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch20_21_2026-11-29_Graded_Report.html")},
    {"cat": "chapter", "paper": "P3", "code": "MAS-CH22-23", "title": "Master Exam Paper 3: Chapters 22 & 23 (AI, Dijkstra/A* & ADTs)", "marks": "75 Marks", "time": "90 phút", "status": "graded", "score": "57 / 75 (76%)", "grade": "A", "date": "03/12/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter22_23.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch22_23_2026-12-03_Graded_Report.html")},
    {"cat": "chapter", "paper": "P4", "code": "MAS-CH24-25", "title": "Master Exam: Chapters 24 & 25 (Recursion & Programming Paradigms)", "marks": "75 Marks", "time": "90 phút", "status": "graded", "score": "57 / 75 (76%)", "grade": "A", "date": "07/12/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter24_25.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch24_25_2026-12-07_Graded_Report.html")},
    {"cat": "chapter", "paper": "P4", "code": "MAS-CH26-27", "title": "Master Exam: Chapters 26 & 27 (File Processing, Exceptions & OOP)", "marks": "75 Marks", "time": "90 phút", "status": "ready", "score": "Sẵn sàng thi", "grade": "Mới", "date": "07/12/2026", "href": url_for("exam/Master_Exam_2024_2026_Chapter26_27.html"), "report": None},

    # Daily & Homework Full Mocks (9)
    {"cat": "mock", "paper": "P1", "code": "HW01-P1", "title": "Homework 01: Paper 1 Full Mock (9618/11/M/J/24)", "marks": "75 Marks", "time": "90 phút", "status": "graded", "score": "47 / 75 (62.7%)", "grade": "B", "date": "21/09/2026", "href": url_for("exam/Homework_Paper1_Full_Mock_Exam_75Marks.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Homework_Paper1_MaiDangThanh_Graded_Report.html")},
    {"cat": "mock", "paper": "P2", "code": "HW01-P2", "title": "Homework 01: Paper 2 Full Mock (9618/21/M/J/24)", "marks": "75 Marks", "time": "120 phút", "status": "graded", "score": "67 / 75 (89.3%)", "grade": "A*", "date": "23/09/2026", "href": url_for("exam/Homework_Paper2_Full_Mock_Exam_75Marks.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Homework_Paper2_MaiDangThanh_Graded_Report.html")},
    {"cat": "mock", "paper": "P1", "code": "EX02-P1", "title": "Daily Exam Day 02: Paper 1 Theory (9618/12/M/J/24)", "marks": "75 Marks", "time": "90 phút", "status": "graded", "score": "47 / 75 (62.7%)", "grade": "B", "date": "24/09/2026", "href": url_for("exam/Daily_Exam_Day02_Paper1_Theory_75Marks.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-09-24_Graded_Report.html")},
    {"cat": "mock", "paper": "P2", "code": "EX03-P2", "title": "Daily Exam Day 03: Paper 2 Programming (9618/22/M/J/24)", "marks": "75 Marks", "time": "120 phút", "status": "graded", "score": "50 / 75 (66.7%)", "grade": "A", "date": "28/09/2026", "href": url_for("exam/Daily_Exam_Day03_Paper2_Programming_75Marks.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper2_MaiDangThanh_2026-09-28_Graded_Report.html")},
    {"cat": "mock", "paper": "P1", "code": "EX04-P1", "title": "Daily Exam Day 04: Paper 1 Theory (9618/11/O/N/24)", "marks": "75 Marks", "time": "90 phút", "status": "graded", "score": "41 / 75 (54.7%)", "grade": "C+", "date": "01/10/2026", "href": url_for("exam/Daily_Exam_Day04_Paper1_Theory_75Marks.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-01_Graded_Report.html")},
    {"cat": "mock", "paper": "P1", "code": "EX05-P1", "title": "Daily Exam Day 05: Paper 1 Theory (9618/12/O/N/24)", "marks": "75 Marks", "time": "90 phút", "status": "graded", "score": "52 / 75 (69.3%)", "grade": "A", "date": "04/10/2026", "href": url_for("exam/Daily_Exam_Day05_Paper1_Theory_75Marks.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-04_Graded_Report.html")},
    {"cat": "mock", "paper": "P1", "code": "EX06-P1", "title": "Daily Exam Day 06: Paper 1 Theory (9618/13/O/N/24)", "marks": "75 Marks", "time": "90 phút", "status": "graded", "score": "38 / 75 (50.7%)", "grade": "C", "date": "05/10/2026", "href": url_for("exam/Daily_Exam_Day06_Paper1_Theory_75Marks.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-05_Graded_Report.html")},
    {"cat": "mock", "paper": "P2", "code": "EX07-P2", "title": "Daily Exam Day 07: Paper 2 Programming (9618/21/O/N/24)", "marks": "75 Marks", "time": "120 phút", "status": "ready", "score": "Đã phát đề", "grade": "--", "date": "10/10/2026", "href": url_for("exam/Daily_Exam_Day07_Paper2_Programming_75Marks.html"), "report": None},
    {"cat": "mock", "paper": "P2", "code": "EX08-P2", "title": "Daily Exam Day 08: Paper 2 Programming (9618/22/O/N/24)", "marks": "75 Marks", "time": "120 phút", "status": "ready", "score": "Đã phát đề", "grade": "--", "date": "10/10/2026", "href": url_for("exam/Daily_Exam_Day08_Paper2_Programming_75Marks.html"), "report": None},

    # Special & Grand Master Exams (7)
    {"cat": "special", "paper": "P1", "code": "SPE-TRACE", "title": "Special Thematic Workout: Assembly & Trace Tables", "marks": "60 Marks", "time": "90 phút", "status": "graded", "score": "32.5 / 60 (54.2%)", "grade": "C+", "date": "28/09/2026", "href": url_for("exam/Master_Exam_Assembly_and_Trace_Tables_Special_Workout.html"), "report": url_for("MaiDangThanh/reports/Cambridge_9618_Trace_Table_Master_Workout_MaiDangThanh_2026-09-28_Graded_Report.html")},
    {"cat": "special", "paper": "P1", "code": "MOCK-P1-FULL", "title": "Grand Mock Exam: Paper 1 Comprehensive (Ch 1–10)", "marks": "75 Marks", "time": "90 phút", "status": "ready", "score": "Sẵn sàng thi", "grade": "--", "date": "Tổng kết P1", "href": url_for("exam/Paper1_Full_Mock_Exam_75Marks_Chapters1_10.html"), "report": None},
    {"cat": "special", "paper": "P2", "code": "MOCK-P2-FULL", "title": "Grand Mock Exam: Paper 2 Comprehensive (Ch 12–15)", "marks": "75 Marks", "time": "120 phút", "status": "ready", "score": "Có Mark Scheme", "grade": "--", "date": "Tổng kết P2", "href": url_for("exam/Paper2_Full_Mock_Exam_75Marks_Chapters12_15.html"), "report": url_for("exam/Paper2_Full_Mock_Exam_75Marks_MarkScheme.html")},
    {"cat": "special", "paper": "P2", "code": "MOCK-P2-MS", "title": "Official Mark Scheme: Paper 2 Full Mock Exam", "marks": "75 Marks", "time": "Barem chuẩn", "status": "ready", "score": "Đáp án chi tiết", "grade": "MS", "date": "Tổng kết P2", "href": url_for("exam/Paper2_Full_Mock_Exam_75Marks_MarkScheme.html"), "report": None},
    {"cat": "special", "paper": "P1", "code": "GRAND-P1", "title": "Grand Master Exam: Paper 1 Hardest Questions Edition", "marks": "75 Marks", "time": "90 phút", "status": "ready", "score": "Tuyển tập khó nhất", "grade": "Hardest", "date": "08/10/2026", "href": url_for("exam/Paper1_Grand_Master_Hardest_Questions_75Marks.html"), "report": None},
    {"cat": "special", "paper": "P2", "code": "GRAND-P2", "title": "Grand Master Exam: Paper 2 Hardest Questions Edition", "marks": "75 Marks", "time": "120 phút", "status": "ready", "score": "Tuyển tập khó nhất", "grade": "Hardest", "date": "13/10/2026", "href": url_for("exam/Paper2_Grand_Master_Hardest_Questions_75Marks.html"), "report": None},
    {"cat": "special", "paper": "P3", "code": "MAS-P3-2026", "title": "Paper 3 Master Revision Exam (2026 Series s26_31/32/33)", "marks": "75 Marks", "time": "90 phút", "status": "ready", "score": "Đề tổng hợp S26", "grade": "2026", "date": "09/11/2026", "href": url_for("exam/Paper3_Master_Revision_Exam_2026_Series_75Marks.html"), "report": None},
]

summary_reports = [
    {
        "badge": "Báo Cáo Tổng Kết Giai Đoạn AS",
        "title": "Báo Cáo Tiến Độ & Phân Tích Lỗi Học Tập 15 Chương (Mai Đăng Thành)",
        "desc": "Báo cáo tổng kết toàn diện chặng đường hoàn thành 15 chương AS Level (Paper 1 & Paper 2) kèm biểu đồ năng lực và lộ trình chiến lược.",
        "href": url_for("BAO_CAO_TIEN_DO_HOC_TAP_MAI_DANG_THANH_15_CHAPTERS.html"),
        "pdf": url_for("Báo Cáo Tiến Độ & Phân Tích Lỗi Học Tập 15 Chương - Học sinh Mai Đăng Thành (Cambridge CS 9618).pdf"),
        "color": "indigo",
    },
    {
        "badge": "Sổ Tay Chẩn Đoán Lỗi Sai Paper 1",
        "title": "Tổng Hợp Lỗi Sai & Chiến Lược Ôn Tập Toàn Diện Paper 1",
        "desc": "Phân tích chuyên sâu các lỗi mất điểm qua chuỗi đề Paper 1, giải pháp khắc phục lỗi bỏ trắng và hệ thống từ khóa học thuật chuẩn Cambridge.",
        "href": url_for("MaiDangThanh/reports/Tong_Hop_Loi_Sai_Va_On_Tap_Paper1_MaiDangThanh.html"),
        "pdf": None,
        "color": "rose",
    },
    {
        "badge": "Báo Cáo Dành Cho Phụ Huynh",
        "title": "Báo Cáo Phân Tích Đề Thi & Lộ Trình Cambridge 9618 (Gửi Phụ Huynh)",
        "desc": "Tổng quan cấu trúc kỳ thi quốc tế Cambridge 9618, phân tích trọng số từng chuyên đề 2021–2026 và mục tiêu điểm chuẩn.",
        "href": url_for("CAMBRIDGE_9618_EXAM_ANALYSIS_REPORT_FOR_PARENTS.html"),
        "pdf": None,
        "color": "emerald",
    },
    {
        "badge": "Nhật Ký Tiến Độ & Lỗi Sai Live",
        "title": "Bảng Theo Dõi Tiến Độ Toàn Diện & Sổ Tay Luyện Đề (Markdown Trackers)",
        "desc": "2 tài liệu nhật ký gốc được cập nhật liên tục sau mỗi buổi học, ghi nhận điểm số, chẩn đoán từng câu hỏi và kế hoạch buổi kế tiếp.",
        "href": url_for("AS_9618_Progress_Tracker.md"),
        "href2": url_for("AS_9618_Exam_Practice_and_Error_Tracker.md"),
        "is_md": True,
        "color": "amber",
    },
]

graded_sessions = [
    {
        "id": 20, "date": "07/12/2026", "sortDate": "2026-12-07", "paper": "P4",
        "title": "Master Exam: Chapters 24 & 25 (Recursion & Programming Paradigms)",
        "source": "Cambridge 9618 (2021–2026)", "score": 57, "max": 75, "pct": 76.0, "grade": "A",
        "summary": "Tiếp nối phong độ Grade A (57/68 = 83.8% câu đã làm): Tuyệt đối Recursion Theory (8/8), Programming Paradigms (9/9) và trace Power(2,4) (5/5). Cần khắc phục bỏ trắng trace CALL X(19) (0/5) & Fibonacci(4) (0/2), bổ sung dấu () / dấu chấm . trong Prolog & Pseudocode.",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch24_25_2026-12-07_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch24_25_2026-12-07_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Master_Exam_Ch24_25_Submission_2026-12-07.txt"),
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter24_25.html"),
    },
    {
        "id": 19, "date": "03/12/2026", "sortDate": "2026-12-03", "paper": "P3",
        "title": "Master Exam Paper 3: Chapters 22 & 23 (AI, Dijkstra/A* & ADTs)",
        "source": "Cambridge 9618/31/32/33 (S26)", "score": 57, "max": 75, "pct": 76.0, "grade": "A",
        "summary": "Vững vàng Grade A (hiệu suất câu đã làm 57/63 = 90.5% - Grade A*): Tuyệt đối Dijkstra vs A* Theory (7/7), Binary Search Pseudocode (9/9), BST & Traversals (6/6), Hash Tables & Graphs (6/6), Insertion Sort (8/9). Mất 12đ do bỏ trắng Q3 Dijkstra (0/8) & Q8b Linked List Insertion (0/4).",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch22_23_2026-12-03_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch22_23_2026-12-03_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Master_Exam_Ch22_23_Submission_2026-12-03.txt"),
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter22_23.html"),
    },
    {
        "id": 18, "date": "29/11/2026", "sortDate": "2026-11-29", "paper": "P3",
        "title": "Master Exam Paper 3: Chapters 20 & 21 (System Software & Security)",
        "source": "Cambridge 9618/31/32/33 (S26)", "score": 68, "max": 75, "pct": 90.7, "grade": "A*",
        "summary": "Đạt tuyệt đối 100% tất cả các câu đã làm (68/68đ): Virtual Machines (8/8), OS Paging/Segmentation & PCB (8/8), Lexical/Syntax (6/6), RPN (9/9), Asymmetric & PKI (16/16), Quantum QKD (6/6). Bỏ trống Q5a (3đ) & Q9b TLS (4đ).",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch20_21_2026-11-29_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch20_21_2026-11-29_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Master_Exam_Ch20_21_Submission_2026-11-29.txt"),
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter20_21.html"),
    },
    {
        "id": 17, "date": "25/11/2026", "sortDate": "2026-11-25", "paper": "P3",
        "title": "Master Exam Paper 3: Chapters 18 & 19 (Hardware, VM & Boolean Logic)",
        "source": "Paper 3 Advanced Theory (2024–2026)", "score": 35, "max": 50, "pct": 70.0, "grade": "B",
        "summary": "Xuất sắc ở Mạch cộng Half/Full Adders (9/10), Phân loại Flynn SIMD/MIMD (4/4 tuyệt đối), Control Unit & Load-Store (7/10). Cần bổ sung thuật ngữ Operand Forwarding/Flush ở Pipelining và kết luận tối giản K-map.",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch18_19_2026-11-25_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch18_19_2026-11-25_Graded_Report.txt"),
        "submission": None,
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter18_19.html"),
    },
    {
        "id": 16, "date": "23/11/2026", "sortDate": "2026-11-23", "paper": "P3",
        "title": "Master Exam Paper 3: Chapters 16 & 17 (Data Rep & Communication)",
        "source": "Paper 3 Advanced Theory (2024–2026)", "score": 44, "max": 50, "pct": 88.0, "grade": "A*",
        "summary": "Bứt phá xuất sắc cấp độ A Level: Tuyệt đối User-defined Types (6/6), Floating-point & Normalisation (11/12), CSMA/CD, IMAP & BitTorrent (8/8), File Organisation (8/10), TCP/IP Encapsulation (8/10).",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch16_17_2026-11-23_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Master_Exam_Ch16_17_2026-11-23_Graded_Report.txt"),
        "submission": None,
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter16_17.html"),
    },
    {
        "id": 15, "date": "05/10/2026", "sortDate": "2026-10-05", "paper": "P1",
        "title": "Daily Exam 06: Paper 1 Theory Fundamentals (9618/13/O/N/24)",
        "source": "Past Paper 9618/13/O/N/24", "score": 38, "max": 75, "pct": 50.7, "grade": "C",
        "summary": "Bảo toàn chuẩn Grade C: Tuyệt đối Q1 Logic (5/5), Two's comp (3/3), SQL SUM (3/3), Xóa thanh ghi AND #0 (3/3). Hiệu suất câu đã làm đạt 38/56 (67.9% - Grade B/A); mất 19đ do bỏ trắng 7 vị trí.",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-05_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-05_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-05.txt"),
        "exam_link": url_for("exam/Daily_Exam_Day06_Paper1_Theory_75Marks.html"),
    },
    {
        "id": 14, "date": "04/10/2026", "sortDate": "2026-10-04", "paper": "P1",
        "title": "Daily Exam 05: Paper 1 Theory Fundamentals (9618/12/O/N/24)",
        "source": "Past Paper 9618/12/O/N/24", "score": 52, "max": 75, "pct": 69.3, "grade": "A",
        "summary": "Chính thức vượt chuẩn Grade A quốc tế: Tuyệt đối Database & SQL (12/12đ - 100%), Memory & Embedded (6/6đ), Von Neumann Registers (4/4đ), Bitmap/Vector (6/7đ). Đưa tổng điểm AS (P1+P2) lên 119/150 (79.3%).",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-04_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-04_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-04.txt"),
        "exam_link": url_for("exam/Daily_Exam_Day05_Paper1_Theory_75Marks.html"),
    },
    {
        "id": 13, "date": "01/10/2026", "sortDate": "2026-10-01", "paper": "P1",
        "title": "Daily Exam 04: Paper 1 Theory Fundamentals (9618/11/O/N/24)",
        "source": "Past Paper 9618/11/O/N/24", "score": 41, "max": 75, "pct": 54.7, "grade": "C+",
        "summary": "Phục hồi ngoạn mục ở Database/SQL (12/17đ - 70.6%) và OS/Phần mềm hệ thống (14/17đ - 82.4%). Tuyệt đối phép trừ nhị phân có Carry line (2/2), DLL (3/3) và IDE (4/4).",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-01_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-01_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-10-01.txt"),
        "exam_link": url_for("exam/Daily_Exam_Day04_Paper1_Theory_75Marks.html"),
    },
    {
        "id": 12, "date": "28/09/2026", "sortDate": "2026-09-28b", "paper": "P1",
        "title": "Special Thematic Workout: Assembly Language & Trace Tables",
        "source": "Past Papers 2021–2024 (60m)", "score": 32.5, "max": 60, "pct": 54.2, "grade": "C+",
        "summary": "Tuyệt đối 8/8 ở Q4 (CMI & Search Loop Trace xuất ký tự 'A'); thao tác bitwise (AND, OR, XOR) vững vàng; rèn sâu chế độ gián tiếp LDI và dịch trái LSL.",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Trace_Table_Master_Workout_MaiDangThanh_2026-09-28_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Trace_Table_Master_Workout_MaiDangThanh_2026-09-28_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Trace_Table_Master_Workout_MaiDangThanh_2026-09-28.txt"),
        "exam_link": url_for("exam/Master_Exam_Assembly_and_Trace_Tables_Special_Workout.html"),
    },
    {
        "id": 11, "date": "28/09/2026", "sortDate": "2026-09-28a", "paper": "P2",
        "title": "Daily Exam 03: Paper 2 Programming Skills (9618/22/M/J/24)",
        "source": "Past Paper 9618/22/M/J/24", "score": 50, "max": 75, "pct": 66.7, "grade": "A",
        "summary": "Đạt chuẩn Grade A quốc tế: Kỹ năng viết code xuất sắc (33/36đ - 91.7%) gồm Pythagoras (5/5), hàm chuỗi DeleteSpaces (6/6) và xử lý tệp Stage_2 (8/8). Hiệu suất câu đã làm 50/61 (82.0%).",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper2_MaiDangThanh_2026-09-28_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper2_MaiDangThanh_2026-09-28_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Exam_Paper2_MaiDangThanh_2026-09-28.txt"),
        "exam_link": url_for("exam/Daily_Exam_Day03_Paper2_Programming_75Marks.html"),
    },
    {
        "id": 10, "date": "24/09/2026", "sortDate": "2026-09-24", "paper": "P1",
        "title": "Daily Exam 02: Paper 1 Theory Fundamentals (9618/12/M/J/24)",
        "source": "Past Paper 9618/12/M/J/24", "score": 47, "max": 75, "pct": 62.7, "grade": "B",
        "summary": "Tuyệt đối Logic Gates (6/6), Assembly Tracing (7/7), Nhị phân Two's Comp & Hex (6/6), SQL DDL CREATE/ALTER (5/5), VR & Buffer (16/17). Hiệu suất câu đã làm đạt 47/55 (85.5% - Grade A*).",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-09-24_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-09-24_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Exam_Paper1_MaiDangThanh_2026-09-24.txt"),
        "exam_link": url_for("exam/Daily_Exam_Day02_Paper1_Theory_75Marks.html"),
    },
    {
        "id": 9, "date": "23/09/2026", "sortDate": "2026-09-23", "paper": "P2",
        "title": "Homework 01: Paper 2 Full Mock Exam (9618/21/M/J/24)",
        "source": "Past Paper 9618/21/M/J/24", "score": 67, "max": 75, "pct": 89.3, "grade": "A*",
        "summary": "Bứt phá đỉnh cao Grade A* (+12đ vượt ngưỡng): Đạt 100% tuyệt đối toàn bộ câu viết mã Pseudocode (32/32đ), Flowcharts (9/9), Pythagoras (12/12), Structure Charts & Testing (12/12). Hoàn thành 100% không bỏ trống.",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Homework_Paper2_MaiDangThanh_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Homework_Paper2_MaiDangThanh_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Homework_Paper2_MaiDangThanh_2026-09-23.txt"),
        "exam_link": url_for("exam/Homework_Paper2_Full_Mock_Exam_75Marks.html"),
    },
    {
        "id": 8, "date": "21/09/2026", "sortDate": "2026-09-21", "paper": "P1",
        "title": "Homework 01: Paper 1 Full Mock Exam (9618/11/M/J/24)",
        "source": "Past Paper 9618/11/M/J/24", "score": 47, "max": 75, "pct": 62.7, "grade": "B",
        "summary": "Vượt xa chuẩn C (+8đ): Tuyệt đối Logic Gates (3/3), Translators (4/4), Assembly Tracing (8/8); xuất sắc ở Embedded & Streaming (15/16). Hiệu suất câu đã làm đạt 47/59 (79.7%).",
        "html_report": url_for("MaiDangThanh/reports/Cambridge_9618_Homework_Paper1_MaiDangThanh_Graded_Report.html"),
        "txt_report": url_for("MaiDangThanh/reports/Cambridge_9618_Homework_Paper1_MaiDangThanh_Graded_Report.txt"),
        "submission": url_for("MaiDangThanh/Cambridge_9618_Homework_Paper1_MaiDangThanh_2026-09-21.txt"),
        "exam_link": url_for("exam/Homework_Paper1_Full_Mock_Exam_75Marks.html"),
    },
    {
        "id": 7, "date": "14/09/2026", "sortDate": "2026-09-14b", "paper": "P2",
        "title": "Master Exam: Chapters 14 & 15 (Programming & Software Dev)",
        "source": "Past Papers 2024–2026", "score": 38.5, "max": 50, "pct": 77.0, "grade": "A",
        "summary": "Toàn diện toán tử DIV/MOD (4/4), Built-in string functions (6/6), 5 giai đoạn PDLC (6/6), 3 loại lỗi (6/6), Test Data (4/4) và Bảo trì phần mềm (4/4).",
        "html_report": None,
        "txt_report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch14_15_2026-09-14.txt"),
        "submission": None,
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter14_15.html"),
    },
    {
        "id": 6, "date": "14/09/2026", "sortDate": "2026-09-14a", "paper": "P2",
        "title": "Master Exam: Chapters 12 & 13 (Algorithm Design & Data Structures)",
        "source": "Past Papers 2024–2026", "score": 50, "max": 50, "pct": 100.0, "grade": "A*",
        "summary": "Điểm tuyệt đối 50/50 (100%): Nắm trọn vẹn Structure Chart, BYVAL/BYREF, Trace Table, bản ghi TYPE StudentRec, duyệt ma trận 2D, xử lý File và ADT Stack/Queue.",
        "html_report": None,
        "txt_report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch12_13_2026-09-14.txt"),
        "submission": None,
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter12_13.html"),
    },
    {
        "id": 5, "date": "07/09/2026", "sortDate": "2026-09-07", "paper": "P1",
        "title": "Master Exam: Chapters 9 & 10 (Ethics, Licensing & SQL Databases)",
        "source": "Past Papers 2024–2026", "score": 36, "max": 50, "pct": 72.0, "grade": "B",
        "summary": "Viết code SQL đạt tuyệt đối 10/10 điểm, 4 loại Software License đạt 6/6 điểm, Foreign Key đạt 5/6 điểm. Hoàn thành trọn vẹn lý thuyết Paper 1.",
        "html_report": None,
        "txt_report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch9_10_2026-09-07.txt"),
        "submission": None,
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter9_10.html"),
    },
    {
        "id": 4, "date": "06/09/2026", "sortDate": "2026-09-06", "paper": "P1",
        "title": "Master Exam: Chapters 7, 8 & 9 (System Software & Data Security)",
        "source": "Past Papers 2024–2026", "score": 48, "max": 50, "pct": 96.0, "grade": "A*",
        "summary": "Đỉnh cao lý thuyết (96%): Diễn giải sâu sắc bản chất vật lý Disk Defragmenter, cơ chế OS đa nhiệm phân vùng RAM & chia time slice.",
        "html_report": None,
        "txt_report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch7_8_2026-09-06.txt"),
        "submission": None,
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter7_8.html"),
    },
    {
        "id": 3, "date": "02/09/2026", "sortDate": "2026-09-02", "paper": "P1",
        "title": "Master Exam: Chapters 5 & 6 (Processor Fundamentals & Assembly)",
        "source": "Past Papers 2024–2026", "score": 45, "max": 50, "pct": 90.0, "grade": "A*",
        "summary": "Chuẩn xác 100% từ khóa chu trình F-E Cycle RTN, cơ chế ngắt Interrupt Stack/ISR, Two-Pass Assembler và 5 chế độ định địa chỉ.",
        "html_report": None,
        "txt_report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch5_6_2026-09-02.txt"),
        "submission": None,
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter5_6.html"),
    },
    {
        "id": 2, "date": "30/08/2026", "sortDate": "2026-08-30", "paper": "P1",
        "title": "Master Exam: Chapters 1 & 2 (Information Rep & Networking)",
        "source": "Past Papers 2024–2026", "score": 79, "max": 85, "pct": 93.0, "grade": "A*",
        "summary": "Xuất sắc 93%: Tính toán số âm Two's complement, định lý lấy mẫu Nyquist 44.1kHz, dung lượng Video MiB, quy trình CSMA/CD, Subnet /26 và DNS.",
        "html_report": None,
        "txt_report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Submission_Ch1_2_2026-08-30.txt"),
        "submission": None,
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter1_2.html"),
    },
    {
        "id": 1, "date": "29/08/2026", "sortDate": "2026-08-29", "paper": "P1",
        "title": "Master Exam: Chapters 3 & 4 (Hardware & Logic Circuits)",
        "source": "Past Papers 2024–2026", "score": 48, "max": 50, "pct": 96.0, "grade": "A*",
        "summary": "Điểm gần tuyệt đối 96%: Bảng chân trị 8 hàng (100%), vẽ mạch logic (100%), tụ điện SRAM/DRAM (100%) và cấu tạo ổ từ HDD/SSD (100%).",
        "html_report": None,
        "txt_report": url_for("MaiDangThanh/chapter_exams/Cambridge_9618_Master_Exam_Ch3_4_2026-08-29.txt"),
        "submission": None,
        "exam_link": url_for("exam/Master_Exam_2024_2026_Chapter3_4.html"),
    },
]

extra_resources = {
    "python_hub": url_for("python/index.html"),
    "python_paper4": url_for("python/paper4_practice_bank.html"),
    "python_textbook": url_for("python/textbook_python_tasks.html"),
    "python_cheatsheet": url_for("python/python_cheatsheet.html"),
    "python_day1": url_for("python/day_1_exercises.html"),
    "pseudocode_pdf": url_for("697401-2026-pseudocode-guide-for-teachers.pdf"),
    "full_book_pdf": url_for("book/Cambridge international as and a level computer science.pdf"),
    "chapters_pdf": [url_for(f"book/chapter{i}.pdf") for i in range(1, 30)],
    "qb_index": url_for("question_bank/INDEX.md"),
    "qb_readme": url_for("question_bank/README.md"),
    "qb_recipes": url_for("question_bank/PROMPT_RECIPES.md"),
    "ms_keywords": url_for("CAMBRIDGE_9618_MARK_SCHEME_MASTER_KEYWORDS_AND_RULES.md"),
    "past_analysis": url_for("CAMBRIDGE_9618_PAST_PAPER_ANALYSIS_2021_2026.md"),
    "teaching_rules": url_for("CAMBRIDGE_9618_TEACHING_RULES.md"),
}

data_payload = {
    "reviews": chapter_reviews,
    "revisions": revisions,
    "chapterExams": chapter_exams,
    "exams": exams,
    "labs": labs,
    "summaryReports": summary_reports,
    "gradedSessions": graded_sessions,
    "pastPapers": past_papers,
    "resources": extra_resources,
}

HTML_TEMPLATE = r'''<!DOCTYPE html>
<html lang="vi" data-theme="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Cambridge CS 9618 Teaching &amp; Learning Portal — AS &amp; A Level</title>
  <meta name="description" content="Hệ thống Dashboard với Slidebar Menu bên trái quản lý toàn bộ Chapter Reviews, Master Revisions, Mock Exams và Báo cáo chấm điểm Cambridge International AS &amp; A Level Computer Science (9618).">

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">

  <!-- Chart.js & Marked.js -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>

  <!-- KaTeX -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>

  <style>
    :root {
      --sidebar-w: 280px;
      --topbar-h: 62px;
      --bg-page: #f1f5f9;
      --bg-surface: #ffffff;
      --bg-subtle: #f8fafc;
      --bg-hover: #e2e8f0;
      --sidebar-bg: #0f172a;
      --sidebar-surface: #1e293b;
      --sidebar-border: rgba(148, 163, 184, 0.16);
      --sidebar-text: #e2e8f0;
      --sidebar-muted: #94a3b8;
      --text-main: #0f172a;
      --text-secondary: #334155;
      --text-muted: #475569;
      --border: #e2e8f0;
      --border-strong: #cbd5e1;
      --primary: #1d4ed8;
      --primary-hover: #1e40af;
      --primary-soft: #eff6ff;
      --primary-border: #bfdbfe;
      --success: #047857;
      --success-soft: #ecfdf5;
      --warning: #b45309;
      --warning-soft: #fffbeb;
      --danger: #b91c1c;
      --danger-soft: #fef2f2;
      --purple: #6d28d9;
      --purple-soft: #f5f3ff;
      --teal: #0f766e;
      --teal-soft: #f0fdfa;
      --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.07);
      --shadow-md: 0 8px 22px -4px rgba(15, 23, 42, 0.1);
      --shadow-lg: 0 18px 38px -8px rgba(15, 23, 42, 0.16);
      --radius: 14px;
    }

    [data-theme="dark"] {
      --bg-page: #0b1120;
      --bg-surface: #111827;
      --bg-subtle: #1e293b;
      --bg-hover: #263349;
      --sidebar-bg: #090d16;
      --sidebar-surface: #131c2e;
      --sidebar-border: rgba(148, 163, 184, 0.14);
      --sidebar-text: #f1f5f9;
      --sidebar-muted: #94a3b8;
      --text-main: #f8fafc;
      --text-secondary: #e2e8f0;
      --text-muted: #cbd5e1;
      --border: #1e293b;
      --border-strong: #334155;
      --primary: #3b82f6;
      --primary-hover: #60a5fa;
      --primary-soft: rgba(59, 130, 246, 0.18);
      --primary-border: rgba(96, 165, 250, 0.35);
      --success: #34d399;
      --success-soft: rgba(16, 185, 129, 0.16);
      --warning: #fbbf24;
      --warning-soft: rgba(245, 158, 11, 0.16);
      --danger: #f87171;
      --danger-soft: rgba(239, 68, 68, 0.16);
      --purple: #c4b5fd;
      --purple-soft: rgba(167, 139, 250, 0.16);
      --teal: #2dd4bf;
      --teal-soft: rgba(45, 212, 191, 0.16);
      --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.35);
      --shadow-md: 0 8px 24px -4px rgba(0, 0, 0, 0.5);
      --shadow-lg: 0 20px 40px -8px rgba(0, 0, 0, 0.7);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg-page);
      color: var(--text-main);
      line-height: 1.6;
      min-height: 100vh;
      overflow-x: hidden;
      transition: background 0.2s ease, color 0.2s ease;
    }
    code, .mono { font-family: 'JetBrains Mono', ui-monospace, monospace; }

    /* APP SHELL WITH LEFT SLIDEBAR */
    .app-shell {
      display: flex;
      min-height: 100vh;
      width: 100%;
    }

    .sidebar {
      position: fixed;
      top: 0;
      left: 0;
      bottom: 0;
      width: var(--sidebar-w);
      background: var(--sidebar-bg);
      color: var(--sidebar-text);
      border-right: 1px solid var(--sidebar-border);
      z-index: 80;
      display: flex;
      flex-direction: column;
      transform: translateX(0);
      transition: transform 0.26s cubic-bezier(0.4, 0, 0.2, 1);
      box-shadow: 4px 0 24px rgba(2, 6, 23, 0.25);
    }
    body.sidebar-collapsed .sidebar {
      transform: translateX(-100%);
    }

    .sidebar-backdrop {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(2, 6, 23, 0.58);
      backdrop-filter: blur(2px);
      z-index: 75;
    }

    .main-area {
      flex: 1;
      min-width: 0;
      margin-left: var(--sidebar-w);
      display: flex;
      flex-direction: column;
      min-height: 100vh;
      transition: margin-left 0.26s cubic-bezier(0.4, 0, 0.2, 1);
    }
    body.sidebar-collapsed .main-area {
      margin-left: 0;
    }

    @media (max-width: 1024px) {
      .main-area { margin-left: 0 !important; }
      .sidebar { transform: translateX(-100%); }
      body.sidebar-mobile-open .sidebar { transform: translateX(0); }
      body.sidebar-mobile-open .sidebar-backdrop { display: block; }
    }

    /* SIDEBAR CONTENT */
    .sb-header {
      padding: 16px 16px 14px;
      border-bottom: 1px solid var(--sidebar-border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }
    .sb-brand {
      display: flex;
      align-items: center;
      gap: 10px;
      cursor: pointer;
      min-width: 0;
    }
    .sb-logo {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      background: linear-gradient(135deg, #2563eb 0%, #0ea5e9 100%);
      color: #ffffff;
      font-weight: 800;
      font-size: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
    }
    .sb-brand-title { font-size: 14.5px; font-weight: 800; color: #ffffff; line-height: 1.25; }
    .sb-brand-sub { font-size: 11.5px; color: var(--sidebar-muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .sb-close-mobile {
      display: none;
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid var(--sidebar-border);
      color: #ffffff;
      width: 32px;
      height: 32px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 15px;
      align-items: center;
      justify-content: center;
    }
    @media (max-width: 1024px) {
      .sb-close-mobile { display: inline-flex; }
    }

    .sb-scroll {
      flex: 1;
      overflow-y: auto;
      padding: 14px 12px 20px;
      scrollbar-width: thin;
      scrollbar-color: rgba(148,163,184,0.3) transparent;
    }
    .sb-group-label {
      font-size: 10.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: var(--sidebar-muted);
      padding: 6px 10px 8px;
    }

    .sb-item-wrap { margin-bottom: 4px; }
    .sb-btn {
      width: 100%;
      border: 1px solid transparent;
      background: transparent;
      color: var(--sidebar-text);
      padding: 9px 11px;
      border-radius: 10px;
      font-size: 13.5px;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      text-align: left;
      transition: 0.15s;
    }
    .sb-btn:hover { background: var(--sidebar-surface); }
    .sb-btn.active {
      background: linear-gradient(135deg, #1d4ed8, #2563eb);
      color: #ffffff;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.32);
    }
    .sb-btn-left {
      display: flex;
      align-items: center;
      gap: 9px;
      min-width: 0;
    }
    .sb-btn-left span:last-child {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    .sb-btn-right {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-shrink: 0;
    }
    .sb-count {
      font-size: 11px;
      font-family: 'JetBrains Mono', monospace;
      padding: 1px 7px;
      border-radius: 999px;
      background: rgba(148, 163, 184, 0.18);
      color: #e2e8f0;
    }
    .sb-btn.active .sb-count {
      background: rgba(255, 255, 255, 0.22);
      color: #ffffff;
    }
    .sb-caret {
      font-size: 10px;
      color: var(--sidebar-muted);
      transition: transform 0.2s;
    }
    .sb-item-wrap.expanded .sb-caret { transform: rotate(90deg); }
    .sb-btn.active .sb-caret { color: #ffffff; }

    .sb-submenu {
      display: none;
      padding: 4px 0 6px 14px;
      margin-left: 16px;
      border-left: 1px solid rgba(148, 163, 184, 0.22);
    }
    .sb-item-wrap.expanded > .sb-submenu { display: block; }

    .sb-sub-btn {
      width: 100%;
      background: transparent;
      border: none;
      color: #cbd5e1;
      padding: 6px 10px;
      border-radius: 7px;
      font-size: 12.5px;
      font-weight: 500;
      text-align: left;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      transition: 0.15s;
    }
    .sb-sub-btn:hover { background: var(--sidebar-surface); color: #ffffff; }
    .sb-sub-btn.active { background: rgba(59, 130, 246, 0.24); color: #93c5fd; font-weight: 700; }

    /* QUICK CHAPTER JUMP IN SIDEBAR */
    .sb-divider {
      border-top: 1px solid var(--sidebar-border);
      margin: 12px 4px;
    }
    .sb-jump-list {
      max-height: 280px;
      overflow-y: auto;
      padding-right: 4px;
    }
    .sb-jump-item {
      width: 100%;
      border: none;
      background: transparent;
      color: #cbd5e1;
      padding: 6px 10px;
      border-radius: 7px;
      font-size: 12px;
      text-align: left;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 8px;
      transition: 0.15s;
    }
    .sb-jump-item:hover { background: var(--sidebar-surface); color: #ffffff; }
    .sb-jump-item.active { background: rgba(59, 130, 246, 0.25); color: #ffffff; font-weight: 700; }
    .sb-jump-modes {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 4px;
      margin: 4px 0 8px;
      padding: 3px;
      background: rgba(15, 23, 42, 0.55);
      border-radius: 8px;
      border: 1px solid rgba(148, 163, 184, 0.18);
    }
    .sb-mode-btn {
      border: none;
      background: transparent;
      color: #94a3b8;
      padding: 4px 6px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      transition: 0.15s;
    }
    .sb-mode-btn:hover { color: #ffffff; background: rgba(255,255,255,0.08); }
    .sb-mode-btn.active { background: #2563eb; color: #ffffff; }
    .sb-jump-tag {
      font-family: 'JetBrains Mono', monospace;
      font-size: 10.5px;
      font-weight: 700;
      color: #60a5fa;
      flex-shrink: 0;
      width: 44px;
    }
    .sb-jump-title {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .sb-footer {
      padding: 12px;
      border-top: 1px solid var(--sidebar-border);
      display: flex;
      gap: 8px;
    }
    .sb-foot-btn {
      flex: 1;
      background: var(--sidebar-surface);
      color: #f8fafc;
      border: 1px solid rgba(148, 163, 184, 0.22);
      padding: 8px 10px;
      border-radius: 9px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: 0.15s;
    }
    .sb-foot-btn:hover { border-color: #60a5fa; background: #263349; }

    /* TOP UTILITY BAR */
    .topbar {
      position: sticky;
      top: 0;
      z-index: 50;
      height: var(--topbar-h);
      background: var(--bg-surface);
      border-bottom: 1px solid var(--border);
      padding: 0 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      box-shadow: var(--shadow-sm);
    }
    .topbar-left {
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }
    .toggle-sb-btn {
      width: 38px;
      height: 38px;
      border-radius: 10px;
      border: 1px solid var(--border-strong);
      background: var(--bg-subtle);
      color: var(--text-main);
      font-size: 18px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      transition: 0.15s;
    }
    .toggle-sb-btn:hover { border-color: var(--primary); color: var(--primary); background: var(--primary-soft); }
    .breadcrumb {
      font-size: 14px;
      font-weight: 700;
      color: var(--text-main);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .breadcrumb-sub {
      font-size: 12px;
      color: var(--text-muted);
      font-weight: 500;
    }

    .topbar-right {
      display: flex;
      align-items: center;
      gap: 10px;
      flex: 1;
      justify-content: flex-end;
      min-width: 0;
    }
    .search-wrap {
      position: relative;
      width: 100%;
      max-width: 360px;
    }
    .search-input {
      width: 100%;
      padding: 8px 56px 8px 34px;
      border-radius: 10px;
      border: 1px solid var(--border-strong);
      background: var(--bg-subtle);
      color: var(--text-main);
      font-size: 13.5px;
      outline: none;
      transition: 0.2s;
    }
    .search-input::placeholder { color: var(--text-muted); }
    .search-input:focus {
      border-color: var(--primary);
      background: var(--bg-surface);
      box-shadow: 0 0 0 3px var(--primary-soft);
    }
    .search-icon {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-muted);
      font-size: 14px;
      pointer-events: none;
    }
    .search-kbd {
      position: absolute;
      right: 10px;
      top: 50%;
      transform: translateY(-50%);
      font-size: 11px;
      padding: 1px 6px;
      border-radius: 5px;
      background: var(--bg-surface);
      border: 1px solid var(--border-strong);
      color: var(--text-muted);
      font-family: 'JetBrains Mono', monospace;
      pointer-events: none;
    }

    /* MAIN CONTENT */
    .main-wrap {
      flex: 1;
      padding: 24px 24px 56px;
      max-width: 1340px;
      width: 100%;
      margin: 0 auto;
    }
    @media (max-width: 720px) {
      .main-wrap { padding: 16px 14px 48px; }
      .topbar { padding: 0 12px; gap: 8px; }
      .breadcrumb { font-size: 13px; max-width: 120px; }
      .breadcrumb-sub { display: none; }
      .search-wrap { max-width: 175px; }
      .search-input { padding: 7px 10px 7px 30px; font-size: 12.5px; }
      .search-kbd { display: none; }
      .reader-toolbar { padding: 10px 12px; }
      .reader-title-wrap { flex: 1 1 100%; }
    }

    .tab-panel { display: none; animation: fadeIn 0.2s ease; }
    .tab-panel.active { display: block; }
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(4px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* EMBEDDED READER VIEW */
    .reader-panel {
      display: none;
      flex-direction: column;
      height: calc(100vh - var(--topbar-h));
      background: var(--bg-surface);
    }
    .reader-panel.active { display: flex; }
    .reader-toolbar {
      padding: 10px 18px;
      border-bottom: 1px solid var(--border);
      background: var(--bg-subtle);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
    }
    .reader-title-wrap {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
      flex: 1;
    }
    .reader-title {
      font-size: 14px;
      font-weight: 700;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .reader-actions {
      display: flex;
      align-items: center;
      gap: 7px;
      flex-wrap: wrap;
    }
    .reader-frame {
      flex: 1;
      width: 100%;
      border: none;
      background: #ffffff;
    }

    /* HERO BANNER */
    .hero {
      background: linear-gradient(135deg, #0b1938 0%, #1e3a8a 58%, #0369a1 100%);
      color: #ffffff;
      border-radius: 18px;
      padding: 26px 28px;
      margin-bottom: 22px;
      box-shadow: var(--shadow-lg);
      position: relative;
      overflow: hidden;
    }
    .hero-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 20px;
      flex-wrap: wrap;
    }
    .hero-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(255, 255, 255, 0.16);
      border: 1px solid rgba(255, 255, 255, 0.25);
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 700;
      margin-bottom: 10px;
    }
    .hero h1 { font-size: clamp(21px, 2.8vw, 28px); font-weight: 800; letter-spacing: -0.3px; margin-bottom: 8px; }
    .hero p { color: #e2e8f0; max-width: 720px; font-size: 14px; }
    .hero-milestone {
      background: rgba(15, 23, 42, 0.48);
      border: 1px solid rgba(148, 163, 184, 0.35);
      border-radius: 14px;
      padding: 14px 18px;
      min-width: 255px;
    }
    .hero-milestone-label { font-size: 11px; text-transform: uppercase; letter-spacing: 0.6px; color: #93c5fd; font-weight: 700; margin-bottom: 4px; }
    .hero-milestone-score { font-size: 24px; font-weight: 800; color: #34d399; line-height: 1.2; }
    .hero-milestone-sub { font-size: 12.5px; color: #f1f5f9; margin-top: 4px; }

    .roadmap-strip {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 12px;
      margin-top: 20px;
      padding-top: 18px;
      border-top: 1px solid rgba(255, 255, 255, 0.16);
    }
    .roadmap-step {
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.16);
      border-radius: 12px;
      padding: 11px 13px;
    }
    .roadmap-step-head { display: flex; justify-content: space-between; align-items: center; gap: 6px; font-size: 12.5px; font-weight: 700; margin-bottom: 4px; }
    .roadmap-badge-pass { background: #047857; color: #fff; padding: 2px 8px; border-radius: 999px; font-size: 10.5px; white-space: nowrap; flex-shrink: 0; }
    .roadmap-badge-active { background: #0369a1; color: #fff; padding: 2px 8px; border-radius: 999px; font-size: 10.5px; white-space: nowrap; flex-shrink: 0; }
    .roadmap-step-desc { font-size: 12px; color: #e2e8f0; }

    /* KPI GRID */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(185px, 1fr));
      gap: 14px;
      margin-bottom: 24px;
    }
    .kpi-card {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px 18px;
      box-shadow: var(--shadow-sm);
      cursor: pointer;
      transition: 0.18s;
      min-width: 0;
    }
    .kpi-card:hover { transform: translateY(-3px); border-color: var(--primary); box-shadow: var(--shadow-md); }
    .kpi-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
    .kpi-label { font-size: 12.5px; font-weight: 700; color: var(--text-muted); }
    .kpi-icon { width: 34px; height: 34px; border-radius: 9px; display: flex; align-items: center; justify-content: center; font-size: 17px; }
    .kpi-val { font-size: 24px; font-weight: 800; letter-spacing: -0.4px; }
    .kpi-foot { font-size: 12px; color: var(--text-muted); margin-top: 4px; }

    /* SECTION HEADERS */
    .section-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 14px;
      margin-bottom: 16px;
      flex-wrap: wrap;
    }
    .section-title { font-size: 18.5px; font-weight: 800; letter-spacing: -0.25px; display: flex; align-items: center; gap: 8px; }
    .section-sub { font-size: 13.5px; color: var(--text-muted); margin-top: 2px; }

    /* HUB CARDS */
    .hub-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(min(100%, 250px), 1fr));
      gap: 14px;
      margin-bottom: 24px;
    }
    .hub-card {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: 15px;
      padding: 20px;
      box-shadow: var(--shadow-sm);
      cursor: pointer;
      transition: 0.18s;
      display: flex;
      flex-direction: column;
      min-width: 0;
    }
    .hub-card:hover { transform: translateY(-3px); border-color: var(--primary); box-shadow: var(--shadow-md); }
    .hub-card h3 { font-size: 16px; font-weight: 800; margin: 10px 0 6px; }
    .hub-card p { font-size: 13px; color: var(--text-muted); flex: 1; margin-bottom: 12px; }
    .hub-card-cta { font-size: 13px; font-weight: 700; color: var(--primary); }

    /* CHARTS */
    .charts-grid {
      display: grid;
      grid-template-columns: 1.65fr 1fr;
      gap: 16px;
      margin-bottom: 24px;
    }
    @media (max-width: 960px) { .charts-grid { grid-template-columns: 1fr; } }
    .panel-card {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px;
      box-shadow: var(--shadow-sm);
      min-width: 0;
    }
    .panel-card h3 { font-size: 15.5px; font-weight: 800; margin-bottom: 4px; }
    .panel-sub { font-size: 12.5px; color: var(--text-muted); margin-bottom: 14px; }
    .chart-box { position: relative; height: 280px; width: 100%; }

    /* FILTER BAR */
    .filter-bar { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 16px; align-items: center; }
    .filter-btn {
      border: 1px solid var(--border-strong);
      background: var(--bg-surface);
      color: var(--text-secondary);
      padding: 7px 14px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: 0.15s;
    }
    .filter-btn:hover { border-color: var(--primary); color: var(--primary); }
    .filter-btn.active { background: var(--primary); border-color: var(--primary); color: #ffffff; }

    /* ITEM CARDS */
    .cards-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(min(100%, 315px), 1fr));
      gap: 15px;
    }
    .item-card {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 18px 20px;
      box-shadow: var(--shadow-sm);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-width: 0;
      overflow-wrap: break-word;
      transition: 0.18s;
    }
    .item-card:hover { border-color: var(--primary); box-shadow: var(--shadow-md); transform: translateY(-2px); }
    .item-meta { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 10px; flex-wrap: wrap; }

    .pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 11.5px;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: 999px;
    }
    .pill-p1 { background: var(--primary-soft); color: var(--primary); }
    .pill-p2 { background: var(--purple-soft); color: var(--purple); }
    .pill-p3 { background: var(--success-soft); color: var(--success); }
    .pill-p4 { background: var(--teal-soft); color: var(--teal); }
    .pill-all { background: var(--warning-soft); color: var(--warning); }

    .grade-badge {
      font-family: 'JetBrains Mono', monospace;
      font-size: 11.5px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 7px;
    }
    .grade-astar { background: var(--success-soft); color: var(--success); border: 1px solid rgba(16,185,129,0.3); }
    .grade-a { background: var(--primary-soft); color: var(--primary); border: 1px solid var(--primary-border); }
    .grade-b { background: var(--warning-soft); color: var(--warning); border: 1px solid rgba(245,158,11,0.3); }
    .grade-neutral { background: var(--bg-subtle); color: var(--text-muted); border: 1px solid var(--border-strong); }

    .item-title { font-size: 15.5px; font-weight: 700; margin-bottom: 6px; line-height: 1.38; color: var(--text-main); }
    .item-desc { font-size: 13px; color: var(--text-muted); margin-bottom: 14px; flex: 1; }
    .item-actions { display: flex; gap: 8px; flex-wrap: wrap; padding-top: 12px; border-top: 1px solid var(--border); }

    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 8px 12px;
      border-radius: 9px;
      font-size: 12.5px;
      font-weight: 700;
      text-decoration: none;
      cursor: pointer;
      border: 1px solid transparent;
      transition: 0.15s;
      white-space: nowrap;
    }
    .btn-primary { background: var(--primary); color: #ffffff; flex: 1; }
    .btn-primary:hover { background: var(--primary-hover); }
    .btn-outline { background: var(--bg-subtle); color: var(--text-secondary); border-color: var(--border-strong); }
    .btn-outline:hover { border-color: var(--primary); color: var(--primary); background: var(--primary-soft); }
    .btn-success { background: var(--success-soft); color: var(--success); border-color: rgba(16,185,129,0.35); }
    .btn-success:hover { background: var(--success); color: #ffffff; }

    /* REPORTS TIMELINE */
    .exec-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 15px; margin-bottom: 24px; }
    .report-row {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 16px 20px;
      margin-bottom: 12px;
      box-shadow: var(--shadow-sm);
      display: grid;
      grid-template-columns: 122px 1fr auto;
      gap: 16px;
      align-items: center;
      min-width: 0;
    }
    .report-row:hover { border-color: var(--primary); box-shadow: var(--shadow-md); }
    @media (max-width: 860px) { .report-row { grid-template-columns: 1fr; gap: 12px; } }
    .report-score-box { text-align: center; padding: 10px; border-radius: 11px; background: var(--bg-subtle); border: 1px solid var(--border); }
    .report-pct { font-size: 21px; font-weight: 800; line-height: 1.15; font-family: 'JetBrains Mono', monospace; }
    .report-raw { font-size: 12px; color: var(--text-muted); font-family: 'JetBrains Mono', monospace; margin-top: 2px; }
    .report-info { min-width: 0; }
    .report-info h4 { font-size: 15px; font-weight: 700; margin-bottom: 4px; }
    .report-info p { font-size: 13px; color: var(--text-muted); }
    .report-links { display: flex; flex-direction: column; gap: 7px; min-width: 175px; }
    @media (max-width: 860px) { .report-links { flex-direction: row; flex-wrap: wrap; } }

    /* PAST PAPER FINDER */
    .finder-box {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px;
      margin-bottom: 22px;
      box-shadow: var(--shadow-sm);
    }
    .finder-controls { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 14px; }
    .select-input {
      padding: 9px 14px;
      border-radius: 10px;
      border: 1px solid var(--border-strong);
      background: var(--bg-subtle);
      color: var(--text-main);
      font-size: 13.5px;
      font-weight: 600;
      outline: none;
    }
    .pp-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(min(100%, 230px), 1fr));
      gap: 10px;
      max-height: 400px;
      overflow-y: auto;
      padding-right: 4px;
    }
    .pp-item {
      background: var(--bg-subtle);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 13px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      font-size: 13px;
    }
    .pp-links { display: flex; gap: 6px; }
    .pp-links a { padding: 4px 9px; border-radius: 6px; font-size: 11.5px; font-weight: 700; text-decoration: none; }
    .pp-qp { background: var(--primary-soft); color: var(--primary); }
    .pp-qp:hover { background: var(--primary); color: #fff; }
    .pp-ms { background: var(--success-soft); color: var(--success); }
    .pp-ms:hover { background: var(--success); color: #fff; }

    .chapter-pdf-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(112px, 1fr)); gap: 8px; margin-top: 14px; }
    .ch-pdf-link {
      padding: 8px 10px;
      border-radius: 8px;
      background: var(--bg-subtle);
      border: 1px solid var(--border-strong);
      color: var(--text-secondary);
      text-decoration: none;
      font-size: 12.5px;
      font-weight: 600;
      text-align: center;
      transition: 0.15s;
    }
    .ch-pdf-link:hover { border-color: var(--primary); color: var(--primary); background: var(--primary-soft); }

    /* SEARCH BANNER */
    .search-banner {
      display: none;
      background: var(--primary-soft);
      border: 1px solid var(--primary-border);
      border-radius: 12px;
      padding: 12px 16px;
      margin-bottom: 18px;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }
    .search-banner.active { display: flex; }

    /* MODAL VIEWER */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.68);
      backdrop-filter: blur(4px);
      z-index: 120;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }
    .modal-backdrop.open { display: flex; }
    .modal-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-strong);
      border-radius: 18px;
      width: 100%;
      max-width: 980px;
      max-height: 88vh;
      display: flex;
      flex-direction: column;
      box-shadow: var(--shadow-lg);
      overflow: hidden;
    }
    .modal-header {
      padding: 14px 20px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      background: var(--bg-subtle);
    }
    .modal-header h3 { font-size: 15px; font-weight: 700; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .modal-body { padding: 24px 28px; overflow-y: auto; font-size: 14.5px; line-height: 1.7; }
    .modal-body pre.raw-txt {
      white-space: pre-wrap;
      word-break: break-word;
      font-family: 'JetBrains Mono', monospace;
      font-size: 13px;
      background: var(--bg-subtle);
      padding: 18px;
      border-radius: 12px;
      border: 1px solid var(--border);
    }
    .md-content h1, .md-content h2, .md-content h3 { margin: 20px 0 10px; line-height: 1.35; }
    .md-content p, .md-content ul, .md-content ol, .md-content blockquote { margin-bottom: 12px; }
    .md-content ul, .md-content ol { padding-left: 22px; }
    .md-content blockquote { border-left: 4px solid var(--primary); background: var(--bg-subtle); padding: 12px 16px; border-radius: 0 10px 10px 0; }
    .md-content table { width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 13px; display: block; overflow-x: auto; }
    .md-content th, .md-content td { border: 1px solid var(--border-strong); padding: 8px 11px; text-align: left; }
    .md-content th { background: var(--bg-subtle); font-weight: 700; }
    .md-content a { color: var(--primary); font-weight: 600; }

    footer {
      border-top: 1px solid var(--border);
      padding: 20px 24px;
      text-align: center;
      font-size: 13px;
      color: var(--text-muted);
    }
  </style>
</head>
<body>

<div class="sidebar-backdrop" onclick="closeMobileSidebar()"></div>

<div class="app-shell">
  <!-- LEFT SLIDEBAR MENU -->
  <aside class="sidebar" id="sidebar" aria-label="Slidebar Navigation">
    <div class="sb-header">
      <div class="sb-brand" onclick="switchTab('overview')">
        <div class="sb-logo">CS</div>
        <div style="min-width:0;">
          <div class="sb-brand-title">Cambridge CS 9618</div>
          <div class="sb-brand-sub">AS &amp; A Level Teaching Hub</div>
        </div>
      </div>
      <button class="sb-close-mobile" onclick="closeMobileSidebar()" aria-label="Đóng menu">✕</button>
    </div>

    <div class="sb-scroll">
      <div class="sb-group-label">Điều Hướng Chính</div>

      <div class="sb-item-wrap">
        <button class="sb-btn active" data-tab="overview" onclick="switchTab('overview')">
          <span class="sb-btn-left"><span>🏠</span><span>Tổng Quan</span></span>
        </button>
      </div>

      <!-- CHAPTER REVIEWS MENU -->
      <div class="sb-item-wrap expanded" id="sb-group-reviews">
        <button class="sb-btn" data-tab="reviews" onclick="toggleGroupAndTab('sb-group-reviews', 'reviews', 'ALL')">
          <span class="sb-btn-left"><span>📖</span><span>Chapter Reviews</span></span>
          <span class="sb-btn-right"><span class="sb-count">29</span><span class="sb-caret">▶</span></span>
        </button>
        <div class="sb-submenu">
          <button class="sb-sub-btn" onclick="jumpFilter('reviews', 'ALL', this)">Tất cả 29 chương (Ch 1–29)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('reviews', 'P1', this)">AS Paper 1 (Ch 1–10)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('reviews', 'P2', this)">AS Paper 2 (Ch 11–15)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('reviews', 'P3', this)">A2 Paper 3 (Ch 16–23)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('reviews', 'P4', this)">A2 Paper 4 (Ch 24–29)</button>
        </div>
      </div>

      <!-- CHAPTER REVISIONS MENU (MIRRORS CHAPTER REVIEWS 1-TO-1) -->
      <div class="sb-item-wrap" id="sb-group-revisions">
        <button class="sb-btn" data-tab="revisions" onclick="toggleGroupAndTab('sb-group-revisions', 'revisions', 'ALL')">
          <span class="sb-btn-left"><span>🧠</span><span>Chapter Revisions</span></span>
          <span class="sb-btn-right"><span class="sb-count">29</span><span class="sb-caret">▶</span></span>
        </button>
        <div class="sb-submenu">
          <button class="sb-sub-btn" onclick="jumpFilter('revisions', 'ALL', this)">Tất cả 29 chương (Ch 1–29)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('revisions', 'P1', this)">AS Paper 1 (Ch 1–10)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('revisions', 'P2', this)">AS Paper 2 (Ch 11–15)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('revisions', 'P3', this)">A2 Paper 3 (Ch 16–23)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('revisions', 'P4', this)">Part 4 Practical (Ch 24–29)</button>
        </div>
      </div>

      <!-- EXAMS MENU -->
      <div class="sb-item-wrap" id="sb-group-exams">
        <button class="sb-btn" data-tab="exams" onclick="toggleGroupAndTab('sb-group-exams', 'exams', 'BY_CH_ALL')">
          <span class="sb-btn-left"><span>📝</span><span>Bài Thi Exam</span></span>
          <span class="sb-btn-right"><span class="sb-count">59</span><span class="sb-caret">▶</span></span>
        </button>
        <div class="sb-submenu">
          <button class="sb-sub-btn" onclick="jumpFilter('exams', 'BY_CH_ALL', this)">Đề Theo Từng Chương (29)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('exams', 'BY_CH_P1', this)">• Đề Ch 1–10 (Paper 1)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('exams', 'BY_CH_P2', this)">• Đề Ch 11–15 (Paper 2)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('exams', 'BY_CH_P3', this)">• Đề Ch 16–23 (Paper 3)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('exams', 'BY_CH_P4', this)">• Đề Ch 24–29 (Part 4)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('exams', 'MOCK_SPECIAL', this)">Full Mocks &amp; Grand Master (16)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('exams', 'PAIRED_LEGACY', this)">Đề Cặp Chương Đã Thi (14)</button>
        </div>
      </div>

      <!-- LABS, SIMULATORS & HOMEWORK MENU -->
      <div class="sb-item-wrap" id="sb-group-labs">
        <button class="sb-btn" data-tab="labs" onclick="toggleGroupAndTab('sb-group-labs', 'labs', 'ALL')">
          <span class="sb-btn-left"><span>🛠️</span><span>Labs &amp; Bài Tập</span></span>
          <span class="sb-btn-right"><span class="sb-count">17</span><span class="sb-caret">▶</span></span>
        </button>
        <div class="sb-submenu">
          <button class="sb-sub-btn" onclick="jumpFilter('labs', 'ALL', this)">Tất cả Labs &amp; Guides (17)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('labs', 'sim', this)">Simulators Tương Tác (4)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('labs', 'homework', this)">Bài Tập &amp; Python Code (5)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('labs', 'flashcard', this)">Flashcards &amp; Barem (3)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('labs', 'guide', this)">Cẩm Nang &amp; Playbook (5)</button>
        </div>
      </div>

      <!-- REPORTS MENU -->
      <div class="sb-item-wrap" id="sb-group-reports">
        <button class="sb-btn" data-tab="reports" onclick="toggleGroupAndTab('sb-group-reports', 'reports', 'ALL')">
          <span class="sb-btn-left"><span>📊</span><span>Báo Cáo Chấm Bài</span></span>
          <span class="sb-btn-right"><span class="sb-count">20</span><span class="sb-caret">▶</span></span>
        </button>
        <div class="sb-submenu">
          <button class="sb-sub-btn" onclick="jumpFilter('reports', 'ALL', this)">Tất cả 20 đợt chấm</button>
          <button class="sb-sub-btn" onclick="jumpFilter('reports', 'HTML', this)">Có Báo Cáo Đồ Họa HTML</button>
          <button class="sb-sub-btn" onclick="jumpFilter('reports', 'P3', this)">A Level Paper 3</button>
          <button class="sb-sub-btn" onclick="jumpFilter('reports', 'P4', this)">A Level Part 4 (Ch 24–25)</button>
          <button class="sb-sub-btn" onclick="jumpFilter('reports', 'P1', this)">AS Paper 1 Theory</button>
          <button class="sb-sub-btn" onclick="jumpFilter('reports', 'P2', this)">AS Paper 2 Programming</button>
        </div>
      </div>

      <!-- RESOURCES MENU -->
      <div class="sb-item-wrap">
        <button class="sb-btn" data-tab="resources" onclick="switchTab('resources')">
          <span class="sb-btn-left"><span>📚</span><span>Kho Đề &amp; Python</span></span>
          <span class="sb-btn-right"><span class="sb-count">280+</span></span>
        </button>
      </div>

      <div class="sb-divider"></div>

      <!-- QUICK CHAPTER JUMP (TEACHING MODE) -->
      <div class="sb-item-wrap expanded" id="sb-group-jump">
        <button class="sb-btn" onclick="document.getElementById('sb-group-jump').classList.toggle('expanded')" style="padding:7px 10px;font-size:12px;color:#94a3b8;">
          <span class="sb-btn-left"><span>🎓</span><span>Mở Nhanh Chương 1–29</span></span>
          <span class="sb-caret">▶</span>
        </button>
        <div class="sb-submenu" style="margin-left:6px;padding-left:6px;border-left:none;">
          <div class="sb-jump-modes" id="jumpModeSwitch">
            <button class="sb-mode-btn active" onclick="setJumpMode('reviews', this)">📖 Rev</button>
            <button class="sb-mode-btn" onclick="setJumpMode('revisions', this)">🧠 Ôn</button>
            <button class="sb-mode-btn" onclick="setJumpMode('chapterExams', this)">📝 Đề</button>
          </div>
          <div class="sb-jump-list" id="sidebarChapterJump"></div>
        </div>
      </div>
    </div>

    <div class="sb-footer">
      <button class="sb-foot-btn" onclick="toggleTheme()" title="Đổi giao diện Sáng/Tối">
        <span id="themeIcon">🌙</span> <span id="themeLabel">Tối</span>
      </button>
      <a class="sb-foot-btn" href="https://github.com/QuanDo610/A_Level_CS" target="_blank" rel="noopener">
        GitHub ↗
      </a>
    </div>
  </aside>

  <!-- MAIN WORKSPACE -->
  <div class="main-area">
    <header class="topbar">
      <div class="topbar-left">
        <button class="toggle-sb-btn" onclick="toggleSidebar()" title="Đóng / Mở Slidebar Menu" aria-label="Toggle Slidebar">☰</button>
        <div style="min-width:0;">
          <div class="breadcrumb" id="topBreadcrumb">🏠 Tổng Quan Học Tập &amp; Giảng Dạy</div>
          <div class="breadcrumb-sub">Cambridge International AS &amp; A Level CS (9618) • Mai Đăng Thành</div>
        </div>
      </div>

      <div class="topbar-right">
        <div class="search-wrap">
          <span class="search-icon">🔍</span>
          <input type="text" id="globalSearch" class="search-input" placeholder="Tìm chương, OOP, Recursion, SQL, báo cáo..." autocomplete="off">
          <span class="search-kbd">/</span>
        </div>
      </div>
    </header>

    <!-- EMBEDDED READER VIEW (OPEN ANY REVIEW / REVISION / EXAM / REPORT INLINE) -->
    <section class="reader-panel" id="readerView">
      <div class="reader-toolbar">
        <div class="reader-title-wrap">
          <button class="btn btn-outline" onclick="closeReader()">← Danh sách</button>
          <span class="pill pill-p1" id="readerBadge" style="white-space:nowrap;flex-shrink:0;">Review</span>
          <span class="reader-title" id="readerTitle">Đang xem tài liệu</span>
        </div>
        <div class="reader-actions">
          <button class="btn btn-outline" id="readerPrevBtn" onclick="stepReader(-1)">‹ Bài trước</button>
          <button class="btn btn-outline" id="readerNextBtn" onclick="stepReader(1)">Bài kế tiếp ›</button>
          <button class="btn btn-outline" onclick="toggleSidebar()" title="Ẩn/Hiện menu trái để chiếu bài giảng toàn màn hình">⛶ Slidebar</button>
          <a class="btn btn-primary" id="readerExternalLink" href="#" target="_blank" style="flex:0 0 auto;">↗ Mở tab mới</a>
        </div>
      </div>
      <iframe id="readerFrame" class="reader-frame" src="about:blank" title="Embedded Course Material Viewer"></iframe>
    </section>

    <!-- DASHBOARD PANELS -->
    <main class="main-wrap" id="dashboardWrap">
      <!-- SEARCH BANNER -->
      <div class="search-banner" id="searchBanner">
        <div>
          <strong>🔎 Kết quả tìm kiếm cho:</strong> <span id="searchQueryLabel" class="mono"></span>
          (<span id="searchCountLabel">0</span> tài liệu)
        </div>
        <button class="btn btn-outline" onclick="clearSearch()">✕ Xóa tìm kiếm</button>
      </div>
      <div id="searchResultsPanel" style="display:none;">
        <div class="cards-grid" id="searchResultsGrid"></div>
      </div>

      <!-- TAB 0: OVERVIEW -->
      <section class="tab-panel active" id="panel-overview">
        <div class="hero">
          <div class="hero-top">
            <div>
              <div class="hero-pill">🎓 CAMBRIDGE INTERNATIONAL AS &amp; A LEVEL COMPUTER SCIENCE (9618)</div>
              <h1>Hệ Thống Tài Liệu Giảng Dạy &amp; Theo Dõi Luyện Thi</h1>
              <p>Slidebar bên trái tổ chức mạch lạc trọn bộ <strong>29 chương hết SGK</strong>: <strong>29 Chapter Reviews</strong>, <strong>29 Chapter Revisions (4 Tab Sáng)</strong>, <strong>29 Đề Kho Câu Hỏi 2021–2026 + 30 Mocks</strong>, <strong>17 Labs &amp; Python Coding (87 câu Paper 4 + 44 bài SGK)</strong> và <strong>20 Đợt báo cáo chấm điểm</strong>.</p>
            </div>
            <div class="hero-milestone">
              <div class="hero-milestone-label">Thành tích AS Level (P1 + P2)</div>
              <div class="hero-milestone-score">119 / 150 (79.3%)</div>
              <div class="hero-milestone-sub">🌟 <strong>GRADE A VỮNG VÀNG</strong> • A2 Ch 20–25 đạt 76%–90.7%</div>
            </div>
          </div>

          <div class="roadmap-strip">
            <div class="roadmap-step">
              <div class="roadmap-step-head"><span>Paper 1 • Theory</span><span class="roadmap-badge-pass">PASSED (A)</span></div>
              <div class="roadmap-step-desc">Ch 1–10 • Đỉnh cao 52/75 Marks (69.3% • Grade A)</div>
            </div>
            <div class="roadmap-step">
              <div class="roadmap-step-head"><span>Paper 2 • Programming</span><span class="roadmap-badge-pass">PASSED (A*)</span></div>
              <div class="roadmap-step-desc">Ch 11–15 • Đỉnh cao 67/75 Marks (89.3% • Grade A*)</div>
            </div>
            <div class="roadmap-step">
              <div class="roadmap-step-head"><span>Paper 3 • Advanced Theory</span><span class="roadmap-badge-pass">CH 16–23 DONE</span></div>
              <div class="roadmap-step-desc">Ch 20–21: 90.7% (A*) • Ch 22–23: 76.0% (Grade A)</div>
            </div>
            <div class="roadmap-step">
              <div class="roadmap-step-head"><span>Part 4 • Further Skills</span><span class="roadmap-badge-pass">FULL CH 24–29</span></div>
              <div class="roadmap-step-desc">Ch 24–29 (gồm Assembly &amp; Prolog) • Trọn bộ 29 chương</div>
            </div>
          </div>
        </div>

        <!-- KPI CARDS -->
        <div class="kpi-grid">
          <div class="kpi-card" onclick="switchTab('reviews')">
            <div class="kpi-top"><span class="kpi-label">Chapter Reviews</span><span class="kpi-icon" style="background:var(--primary-soft);color:var(--primary);">📖</span></div>
            <div class="kpi-val">29 Chương</div>
            <div class="kpi-foot">Trọn bộ Ch 1 – Ch 29 + SGK PDF →</div>
          </div>
          <div class="kpi-card" onclick="switchTab('revisions')">
            <div class="kpi-top"><span class="kpi-label">Chapter Revisions</span><span class="kpi-icon" style="background:var(--purple-soft);color:var(--purple);">🧠</span></div>
            <div class="kpi-val">29 Chương</div>
            <div class="kpi-foot">4 Tab chuẩn hóa Sáng • P1–P4 →</div>
          </div>
          <div class="kpi-card" onclick="switchTab('exams')">
            <div class="kpi-top"><span class="kpi-label">Kho Đề Thi Exam</span><span class="kpi-icon" style="background:var(--warning-soft);color:var(--warning);">📝</span></div>
            <div class="kpi-val">29 + 30</div>
            <div class="kpi-foot">Đề theo 29 chương + Full Mocks →</div>
          </div>
          <div class="kpi-card" onclick="switchTab('labs')">
            <div class="kpi-top"><span class="kpi-label">Labs &amp; Bài Tập</span><span class="kpi-icon" style="background:#ecfdf5;color:#047857;">🛠️</span></div>
            <div class="kpi-val">17 Bộ</div>
            <div class="kpi-foot">Python P4 (87 câu), SGK &amp; Sim →</div>
          </div>
          <div class="kpi-card" onclick="switchTab('reports')">
            <div class="kpi-top"><span class="kpi-label">Báo Cáo Chấm Bài</span><span class="kpi-icon" style="background:var(--success-soft);color:var(--success);">📊</span></div>
            <div class="kpi-val">20 Lượt</div>
            <div class="kpi-foot">+ 4 Báo cáo tổng hợp &amp; Trackers →</div>
          </div>
          <div class="kpi-card" onclick="switchTab('resources')">
            <div class="kpi-top"><span class="kpi-label">Đề Gốc 2021–26</span><span class="kpi-icon" style="background:var(--danger-soft);color:var(--danger);">📚</span></div>
            <div class="kpi-val">248 PDF</div>
            <div class="kpi-foot">QP, Mark Schemes &amp; Python Hub →</div>
          </div>
        </div>

        <!-- CONVERSATION HUBS -->
        <div class="section-head">
          <div>
            <div class="section-title">🗂️ Các Phân Hệ Theo Luồng Học Tập &amp; Giảng Dạy</div>
            <div class="section-sub">Chọn nhanh phân hệ bên dưới hoặc từ Slidebar Menu bên tay trái</div>
          </div>
        </div>
        <div class="hub-grid">
          <div class="hub-card" onclick="switchTab('reviews')">
            <span class="pill pill-p1" style="width:fit-content;">PHÂN HỆ 1 • COURSEBOOK</span>
            <h3>📖 Chapter Reviews (Ch 1–29)</h3>
            <p>Bài giảng chi tiết trọn bộ 29 chương SGK Cambridge 9618, sơ đồ SVG sắc nét, công thức KaTeX và nút mở SGK PDF.</p>
            <span class="hub-card-cta">Mở 29 bài Chapter Review →</span>
          </div>
          <div class="hub-card" onclick="switchTab('revisions')">
            <span class="pill pill-p2" style="width:fit-content;">PHÂN HỆ 2 • CHAPTER REVISIONS</span>
            <h3>🧠 Chapter Revisions (29 Chương)</h3>
            <p>Cấu trúc 4 tab đồng bộ chuẩn Sáng cho đủ 29 chương: Blueprint, Matrices, Traps và Flashcards tự kiểm tra.</p>
            <span class="hub-card-cta">Mở 29 Chapter Revisions (P1–P4) →</span>
          </div>
          <div class="hub-card" onclick="switchTab('exams')">
            <span class="pill pill-all" style="width:fit-content;">PHÂN HỆ 3 • KHO ĐỀ &amp; MOCK EXAMS</span>
            <h3>📝 Bài Thi Theo Chương (29 Đề) &amp; Mocks</h3>
            <p>29 bộ đề gom câu hỏi Past Paper 2021–2026 cho từng chương (Ch 1–29), kèm 16 Full Mocks và 14 đề cặp cũ.</p>
            <span class="hub-card-cta">Vào phòng luyện đề →</span>
          </div>
          <div class="hub-card" onclick="switchTab('labs')">
            <span class="pill pill-p4" style="width:fit-content;">PHÂN HỆ 4 • LABS &amp; PYTHON CODE</span>
            <h3>🛠️ Labs, Python Practical &amp; Playbooks</h3>
            <p>Kho thực hành SQL Sandbox, CPU Simulator, trọn bộ 29 đề Python Paper 4 (87 câu), 44 bài SGK và Thần Chú Ch 26–27.</p>
            <span class="hub-card-cta">Mở 17 Labs &amp; Python Coding →</span>
          </div>
          <div class="hub-card" onclick="switchTab('reports')">
            <span class="pill pill-p3" style="width:fit-content;">PHÂN HỆ 5 • GRADED REPORTS</span>
            <h3>📊 Báo Cáo Chấm Bài &amp; Tiến Độ</h3>
            <p>20 đợt chấm bài chi tiết kèm biểu đồ phân tích câu đúng/sai, lỗi bỏ trắng và nhận xét chuyên môn.</p>
            <span class="hub-card-cta">Xem toàn bộ 20 báo cáo →</span>
          </div>
        </div>

        <!-- CHARTS -->
        <div class="charts-grid">
          <div class="panel-card">
            <h3>📈 Biểu Đồ Phong Độ &amp; Điểm Số Qua 20 Đợt Kiểm Tra (%)</h3>
            <div class="panel-sub">Theo dõi từ Ch 1–2 (08/2026) qua Full Mock AS đến A Level Ch 22–23 &amp; Ch 24–25 (12/2026)</div>
            <div class="chart-box"><canvas id="scoreTrajectoryChart"></canvas></div>
          </div>
          <div class="panel-card">
            <h3>🎯 Tỷ Lệ Xếp Loại Grade Đạt Được</h3>
            <div class="panel-sub">Phân bố kết quả 20 bài kiểm tra đã chấm điểm chính thức</div>
            <div class="chart-box"><canvas id="gradeDistChart"></canvas></div>
          </div>
        </div>

        <!-- LATEST REPORTS -->
        <div class="section-head">
          <div>
            <div class="section-title">🕒 Báo Cáo Chấm Điểm Mới Nhất</div>
            <div class="section-sub">5 đợt chấm bài gần đây nhất (cập nhật tới 07/12/2026)</div>
          </div>
          <button class="btn btn-outline" onclick="switchTab('reports')">Xem toàn bộ 20 đợt chấm →</button>
        </div>
        <div id="latestReportsPreview"></div>
      </section>

      <!-- TAB 1: CHAPTER REVIEWS -->
      <section class="tab-panel" id="panel-reviews">
        <div class="section-head">
          <div>
            <div class="section-title">📖 Hệ Thống Bài Giảng Chuyên Sâu (Chapter Reviews)</div>
            <div class="section-sub">29 bài giảng trọn bộ Chapter 1 đến Chapter 29 — bấm "Xem ngay" để dạy/đọc trực tiếp cạnh Slidebar</div>
          </div>
        </div>
        <div class="filter-bar" id="reviewFilters">
          <button class="filter-btn active" data-filter="ALL" onclick="filterReviews('ALL', this)">Tất cả (29)</button>
          <button class="filter-btn" data-filter="P1" onclick="filterReviews('P1', this)">Paper 1 • AS Theory (Ch 1–10)</button>
          <button class="filter-btn" data-filter="P2" onclick="filterReviews('P2', this)">Paper 2 • AS Prog (Ch 11–15)</button>
          <button class="filter-btn" data-filter="P3" onclick="filterReviews('P3', this)">Paper 3 • A2 Theory (Ch 16–23)</button>
          <button class="filter-btn" data-filter="P4" onclick="filterReviews('P4', this)">Part 4 • Further Skills (Ch 24–29)</button>
        </div>
        <div class="cards-grid" id="reviewsGrid"></div>
      </section>

      <!-- TAB 2: CHAPTER REVISIONS (1-TO-1 MIRROR BY PAPER & CHAPTER) -->
      <section class="tab-panel" id="panel-revisions">
        <div class="section-head">
          <div>
            <div class="section-title">🧠 Hệ Thống Ôn Tập Từng Chương (Chapter Revisions)</div>
            <div class="section-sub">29 bộ Revision tách riêng từng chương từ Ch 1 đến Ch 29 — chuẩn 4 Tab Sáng đồng bộ (Blueprint • Matrices • Traps • Flashcards)</div>
          </div>
        </div>
        <div class="filter-bar" id="revisionFilters">
          <button class="filter-btn active" data-filter="ALL" onclick="filterRevisions('ALL', this)">Tất cả (29)</button>
          <button class="filter-btn" data-filter="P1" onclick="filterRevisions('P1', this)">Paper 1 • AS Theory (Ch 1–10)</button>
          <button class="filter-btn" data-filter="P2" onclick="filterRevisions('P2', this)">Paper 2 • AS Prog (Ch 11–15)</button>
          <button class="filter-btn" data-filter="P3" onclick="filterRevisions('P3', this)">Paper 3 • A2 Theory (Ch 16–23)</button>
          <button class="filter-btn" data-filter="P4" onclick="filterRevisions('P4', this)">Part 4 • Further Skills (Ch 24–29)</button>
        </div>
        <div class="cards-grid" id="revisionsGrid"></div>
      </section>

      <!-- TAB 3: EXAMS -->
      <section class="tab-panel" id="panel-exams">
        <div class="section-head">
          <div>
            <div class="section-title">📝 Phòng Luyện Đề &amp; Kho Câu Hỏi Theo Chương</div>
            <div class="section-sub">29 đề gom trọn câu hỏi Past Papers (2021–2026) riêng từng chương kèm Mark Scheme chính thức + 30 đề Mocks/Legacy</div>
          </div>
        </div>
        <div class="filter-bar" id="examFilters">
          <button class="filter-btn active" data-filter="BY_CH_ALL" onclick="filterExams('BY_CH_ALL', this)">Đề Theo Từng Chương (29)</button>
          <button class="filter-btn" data-filter="BY_CH_P1" onclick="filterExams('BY_CH_P1', this)">Paper 1 (Ch 1–10)</button>
          <button class="filter-btn" data-filter="BY_CH_P2" onclick="filterExams('BY_CH_P2', this)">Paper 2 (Ch 11–15)</button>
          <button class="filter-btn" data-filter="BY_CH_P3" onclick="filterExams('BY_CH_P3', this)">Paper 3 (Ch 16–23)</button>
          <button class="filter-btn" data-filter="BY_CH_P4" onclick="filterExams('BY_CH_P4', this)">Part 4 (Ch 24–29)</button>
          <button class="filter-btn" data-filter="MOCK_SPECIAL" onclick="filterExams('MOCK_SPECIAL', this)">Full Mocks &amp; Grand Master (16)</button>
          <button class="filter-btn" data-filter="PAIRED_LEGACY" onclick="filterExams('PAIRED_LEGACY', this)">Đề Cặp Chương Đã Thi (14)</button>
        </div>
        <div class="cards-grid" id="examsGrid"></div>
      </section>

      <!-- TAB 3B: LABS, SIMULATORS & HOMEWORK -->
      <section class="tab-panel" id="panel-labs">
        <div class="section-head">
          <div>
            <div class="section-title">🛠️ Labs, Simulators, Bài Tập &amp; Playbooks</div>
            <div class="section-sub">Kho thực hành tương tác tách riêng khỏi Revision: SQL Sandbox, CPU Simulator, 10 bài tập SQL, Flashcards &amp; Thần Chú</div>
          </div>
        </div>
        <div class="filter-bar" id="labFilters">
          <button class="filter-btn active" data-filter="ALL" onclick="filterLabs('ALL', this)">Tất cả (17)</button>
          <button class="filter-btn" data-filter="sim" onclick="filterLabs('sim', this)">Simulators Tương Tác (4)</button>
          <button class="filter-btn" data-filter="homework" onclick="filterLabs('homework', this)">Bài Tập &amp; Python Code (5)</button>
          <button class="filter-btn" data-filter="flashcard" onclick="filterLabs('flashcard', this)">Flashcards &amp; Barem (3)</button>
          <button class="filter-btn" data-filter="guide" onclick="filterLabs('guide', this)">Cẩm Nang &amp; Playbook (5)</button>
        </div>
        <div class="cards-grid" id="labsGrid"></div>
      </section>

      <!-- TAB 4: REPORTS -->
      <section class="tab-panel" id="panel-reports">
        <div class="section-head">
          <div>
            <div class="section-title">📌 Báo Cáo Tổng Hợp &amp; Sổ Tay Theo Dõi Chiến Lược</div>
            <div class="section-sub">Các báo cáo tổng kết giai đoạn gửi Phụ huynh &amp; Học sinh cùng sổ tay phân tích lỗi sai</div>
          </div>
        </div>
        <div class="exec-grid" id="execReportsGrid"></div>

        <div class="section-head">
          <div>
            <div class="section-title">📊 Nhật Ký Báo Cáo Chấm Bài Qua Từng Buổi Làm Đề (20 Đợt)</div>
            <div class="section-sub">Lưu trữ đầy đủ: Báo cáo đồ họa HTML, Bản chấm chi tiết (.txt), Bài nộp gốc của học sinh và Đề thi</div>
          </div>
        </div>
        <div class="filter-bar" id="reportFilters">
          <button class="filter-btn active" data-filter="ALL" onclick="filterReports('ALL', this)">Tất cả 20 đợt chấm</button>
          <button class="filter-btn" data-filter="HTML" onclick="filterReports('HTML', this)">Có Báo Cáo Đồ Họa HTML (12)</button>
          <button class="filter-btn" data-filter="P4" onclick="filterReports('P4', this)">A Level Part 4 (1)</button>
          <button class="filter-btn" data-filter="P3" onclick="filterReports('P3', this)">A Level Paper 3 (4)</button>
          <button class="filter-btn" data-filter="P2" onclick="filterReports('P2', this)">AS Paper 2 (4)</button>
          <button class="filter-btn" data-filter="P1" onclick="filterReports('P1', this)">AS Paper 1 (11)</button>
        </div>
        <div id="reportsTimeline"></div>
      </section>

      <!-- TAB 5: RESOURCES -->
      <section class="tab-panel" id="panel-resources">
        <div class="section-head">
          <div>
            <div class="section-title">🐍 Python Practical Hub (Paper 4) &amp; Quy Chuẩn Chấm Thi</div>
            <div class="section-sub">Trung tâm luyện code Python thực chiến, hướng dẫn Pseudocode 2026 và Ngân hàng câu hỏi</div>
          </div>
        </div>
        <div class="cards-grid" style="margin-bottom: 24px;" id="resourceHubCards"></div>

        <div class="finder-box">
          <div class="section-head" style="margin-bottom: 12px;">
            <div>
              <div class="section-title">🗂️ Tra Cứu Nhanh 248 Đề Thi Chính Thức Cambridge 9618 (2021 – 2026)</div>
              <div class="section-sub">Mở song song Question Paper (QP) và Mark Scheme (MS) chính thức</div>
            </div>
          </div>
          <div class="finder-controls">
            <select id="ppYear" class="select-input" onchange="renderPastPapers()">
              <option value="ALL">Tất cả các năm (2021 – 2026)</option>
              <option value="2026" selected>Năm 2026 (Summer s26)</option>
              <option value="2025">Năm 2025 (Summer s25 &amp; Winter w25)</option>
              <option value="2024">Năm 2024 (Summer s24 &amp; Winter w24)</option>
              <option value="2023">Năm 2023 (Summer s23 &amp; Winter w23)</option>
              <option value="2022">Năm 2022</option>
              <option value="2021">Năm 2021 (Summer s21 &amp; Winter w21)</option>
            </select>
            <select id="ppPaper" class="select-input" onchange="renderPastPapers()">
              <option value="ALL">Tất cả các Paper (1, 2, 3, 4)</option>
              <option value="1">Paper 1 (11, 12, 13 — AS Theory)</option>
              <option value="2">Paper 2 (21, 22, 23 — AS Programming)</option>
              <option value="3">Paper 3 (31, 32, 33 — A2 Advanced Theory)</option>
              <option value="4">Paper 4 (41, 42, 43 — A2 Practical)</option>
            </select>
          </div>
          <div class="pp-grid" id="pastPapersGrid"></div>
        </div>

        <div class="finder-box">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;">
            <div>
              <h3 style="font-size:17px;font-weight:800;">📘 Sách Giáo Khoa Hodder Cambridge International AS &amp; A Level CS (PDF)</h3>
              <p style="font-size:13px;color:var(--text-muted);">Mở trọn bộ sách gốc (91 MB) hoặc mở riêng lẻ từng chương PDF nhẹ, tải tức thì (Chapter 1 – Chapter 29)</p>
            </div>
            <a id="fullBookBtn" href="#" target="_blank" class="btn btn-primary" style="flex:0 0 auto;">📖 Mở Sách Trọn Bộ PDF</a>
          </div>
          <div class="chapter-pdf-grid" id="chapterPdfGrid"></div>
        </div>
      </section>
    </main>

    <footer>
      Cambridge International AS &amp; A Level Computer Science (9618) • Học sinh: <strong>Mai Đăng Thành</strong> • GitHub: <a href="https://github.com/QuanDo610/A_Level_CS" target="_blank" style="color:var(--primary);text-decoration:none;font-weight:600;">QuanDo610/A_Level_CS</a>
    </footer>
  </div>
</div>

<!-- MODAL VIEWER FOR MD & TXT -->
<div class="modal-backdrop" id="docModal" onclick="if(event.target===this) closeModal()">
  <div class="modal-card">
    <div class="modal-header">
      <h3 id="modalTitle">Xem tài liệu</h3>
      <div style="display:flex;gap:8px;">
        <a id="modalRawLink" href="#" target="_blank" class="btn btn-outline">Mở tab mới ↗</a>
        <button class="btn btn-primary" style="flex:0 0 auto;" onclick="closeModal()">Đóng ✕</button>
      </div>
    </div>
    <div class="modal-body" id="modalBody"></div>
  </div>
</div>

<script>
  const PORTAL_DATA = __PORTAL_DATA_JSON__;
  let currentTab = 'overview';
  let currentReaderList = [];
  let currentReaderIdx = -1;

  const TAB_BREADCRUMBS = {
    overview: '🏠 Tổng Quan Học Tập & Giảng Dạy',
    reviews: '📖 Chapter Reviews (29 Chương • Ch 1–29)',
    revisions: '🧠 Chapter Revisions (29 Chương • P1–P4)',
    exams: '📝 Đề Thi Theo Chương (29) & Full Mocks',
    labs: '🛠️ Labs, Simulators & Python Code (17)',
    reports: '📊 Báo Cáo Chấm Bài & Tiến Độ',
    resources: '📚 Kho Đề Chính Thức (2021–2026) & Python Hub'
  };
  let quickJumpMode = 'reviews';

  function pillClass(paper) {
    if (paper === 'P1') return 'pill-p1';
    if (paper === 'P2') return 'pill-p2';
    if (paper === 'P3') return 'pill-p3';
    if (paper === 'P4') return 'pill-p4';
    return 'pill-all';
  }

  function gradeClass(g) {
    if (!g || g === '--') return 'grade-neutral';
    if (g.includes('A*')) return 'grade-astar';
    if (g.startsWith('A')) return 'grade-a';
    if (g.startsWith('B') || g.startsWith('C')) return 'grade-b';
    return 'grade-neutral';
  }

  function escHtml(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function escJs(s) {
    return String(s).replace(/\\/g, '\\\\').replace(/'/g, "\\'");
  }

  // SIDEBAR CONTROLS
  function toggleSidebar() {
    if (window.innerWidth <= 1024) {
      document.body.classList.toggle('sidebar-mobile-open');
    } else {
      document.body.classList.toggle('sidebar-collapsed');
    }
  }
  function closeMobileSidebar() {
    document.body.classList.remove('sidebar-mobile-open');
  }

  function toggleGroupAndTab(groupId, tabId, filterVal) {
    const grp = document.getElementById(groupId);
    if (grp) grp.classList.toggle('expanded');
    switchTab(tabId);
  }

  function jumpFilter(tabId, filterVal, subBtn) {
    document.querySelectorAll('.sb-sub-btn').forEach(b => b.classList.remove('active'));
    if (subBtn) subBtn.classList.add('active');
    switchTab(tabId);

    const filterMap = {
      reviews: { bar: 'reviewFilters', fn: renderReviews },
      revisions: { bar: 'revisionFilters', fn: renderRevisions },
      exams: { bar: 'examFilters', fn: renderExams },
      labs: { bar: 'labFilters', fn: renderLabs },
      reports: { bar: 'reportFilters', fn: renderReports }
    };
    const cfg = filterMap[tabId];
    if (cfg) {
      document.querySelectorAll(`#${cfg.bar} .filter-btn`).forEach(btn => {
        btn.classList.toggle('active', btn.dataset.filter === filterVal);
      });
      cfg.fn(filterVal);
    }
  }

  function switchTab(tabId) {
    currentTab = tabId;
    closeReader(false);
    clearSearch(false);
    closeMobileSidebar();

    document.querySelectorAll('.sb-btn[data-tab]').forEach(btn => {
      btn.classList.toggle('active', btn.dataset.tab === tabId);
    });
    document.querySelectorAll('.tab-panel').forEach(panel => {
      panel.classList.toggle('active', panel.id === 'panel-' + tabId);
    });
    document.getElementById('topBreadcrumb').textContent = TAB_BREADCRUMBS[tabId] || 'Dashboard';
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  // EMBEDDED READER (TEACHING & READING NEXT TO SLIDEBAR)
  function openInReader(url, title, badge, listKey, idx) {
    closeMobileSidebar();
    if (listKey && PORTAL_DATA[listKey]) {
      currentReaderList = PORTAL_DATA[listKey].map(item => ({
        url: item.href || item.html_report || item.txt_report,
        title: item.ch ? `${item.ch}: ${item.title}` : item.title,
        badge: item.ch || item.tag || item.code || item.paper || 'Tài liệu'
      }));
      currentReaderIdx = typeof idx === 'number' ? idx : -1;
    } else {
      currentReaderList = [{ url, title, badge }];
      currentReaderIdx = 0;
    }
    loadReaderItem(url, title, badge);
  }

  function loadReaderItem(url, title, badge) {
    document.getElementById('dashboardWrap').style.display = 'none';
    const rv = document.getElementById('readerView');
    rv.classList.add('active');
    document.getElementById('readerTitle').textContent = title;
    document.getElementById('readerBadge').textContent = badge || 'Tài liệu';
    document.getElementById('readerExternalLink').href = url;
    document.getElementById('readerFrame').src = url;
    document.getElementById('topBreadcrumb').textContent = `📖 ${title}`;

    const hasPrev = currentReaderIdx > 0;
    const hasNext = currentReaderIdx >= 0 && currentReaderIdx < currentReaderList.length - 1;
    document.getElementById('readerPrevBtn').disabled = !hasPrev;
    document.getElementById('readerNextBtn').disabled = !hasNext;
    document.getElementById('readerPrevBtn').style.opacity = hasPrev ? '1' : '0.45';
    document.getElementById('readerNextBtn').style.opacity = hasNext ? '1' : '0.45';

    // Highlight in sidebar quick jump if matching
    document.querySelectorAll('.sb-jump-item').forEach(el => {
      el.classList.toggle('active', el.dataset.href === url);
    });
  }

  function stepReader(delta) {
    const nextIdx = currentReaderIdx + delta;
    if (nextIdx < 0 || nextIdx >= currentReaderList.length) return;
    currentReaderIdx = nextIdx;
    const item = currentReaderList[nextIdx];
    if (item && item.url) loadReaderItem(item.url, item.title, item.badge);
  }

  function closeReader(restoreScroll = true) {
    const rv = document.getElementById('readerView');
    rv.classList.remove('active');
    document.getElementById('readerFrame').src = 'about:blank';
    document.getElementById('dashboardWrap').style.display = 'block';
    document.getElementById('topBreadcrumb').textContent = TAB_BREADCRUMBS[currentTab] || 'Dashboard';
    document.querySelectorAll('.sb-jump-item').forEach(el => el.classList.remove('active'));
    if (restoreScroll) window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  // MODAL VIEWER FOR .md & .txt
  async function openDoc(url, title) {
    if (window.location.protocol === 'file:') {
      window.open(url, '_blank');
      return;
    }
    const modal = document.getElementById('docModal');
    const body = document.getElementById('modalBody');
    document.getElementById('modalTitle').textContent = title;
    document.getElementById('modalRawLink').href = url;
    body.innerHTML = '<p style="color:var(--text-muted);">Đang tải nội dung tài liệu...</p>';
    modal.classList.add('open');

    try {
      const res = await fetch(url);
      if (!res.ok) throw new Error('HTTP ' + res.status);
      let text = await res.text();
      if (url.endsWith('.md')) {
        text = text.replace(/file:\/\/\/Users\/admin\/Desktop\/ComputerScience\//g, '');
        body.innerHTML = '<div class="md-content">' + marked.parse(text) + '</div>';
        body.querySelectorAll('a').forEach(a => {
          const href = a.getAttribute('href') || '';
          if (!href.startsWith('#')) a.setAttribute('target', '_blank');
        });
        if (window.renderMathInElement) {
          renderMathInElement(body, {
            delimiters: [
              {left: '$$', right: '$$', display: true},
              {left: '\\[', right: '\\]', display: true},
              {left: '\\(', right: '\\)', display: false},
              {left: '$', right: '$', display: false}
            ],
            throwOnError: false
          });
        }
      } else {
        const pre = document.createElement('pre');
        pre.className = 'raw-txt';
        pre.textContent = text;
        body.innerHTML = '';
        body.appendChild(pre);
      }
    } catch (e) {
      closeModal();
      window.open(url, '_blank');
    }
  }

  function closeModal() {
    document.getElementById('docModal').classList.remove('open');
  }

  // SIDEBAR QUICK JUMP RENDER (3 MODES: REVIEWS / REVISIONS / CHAPTER EXAMS)
  function setJumpMode(mode, btn) {
    quickJumpMode = mode;
    document.querySelectorAll('#jumpModeSwitch .sb-mode-btn').forEach(b => b.classList.remove('active'));
    if (btn) btn.classList.add('active');
    renderSidebarQuickJump();
  }

  function renderSidebarQuickJump() {
    const container = document.getElementById('sidebarChapterJump');
    const items = PORTAL_DATA[quickJumpMode] || PORTAL_DATA.reviews;
    container.innerHTML = items.map((r, idx) => `
      <button class="sb-jump-item" data-href="${r.href}" onclick="openInReader('${r.href}', '${escJs(r.ch + ': ' + r.title)}', '${escJs(r.ch)}', '${quickJumpMode}', ${idx})">
        <span class="sb-jump-tag">${escHtml(r.ch)}</span>
        <span class="sb-jump-title">${escHtml(r.title)}</span>
      </button>
    `).join('');
  }

  // RENDER REVIEWS
  function renderReviews(filter = 'ALL') {
    const grid = document.getElementById('reviewsGrid');
    const list = PORTAL_DATA.reviews
      .map((r, idx) => ({ r, idx }))
      .filter(({ r }) => filter === 'ALL' || r.paper === filter);
    grid.innerHTML = list.map(({ r, idx }) => `
      <article class="item-card">
        <div>
          <div class="item-meta">
            <span class="pill ${pillClass(r.paper)}">${escHtml(r.ch)} • ${escHtml(r.paper)} (${escHtml(r.level)})</span>
            <span class="grade-badge ${gradeClass(r.score)}">${escHtml(r.score)}</span>
          </div>
          <div class="item-title">${escHtml(r.title)}</div>
          <div class="item-desc">${escHtml(r.vi)}</div>
        </div>
        <div class="item-actions">
          <button onclick="openInReader('${r.href}', '${escJs(r.ch + ': ' + r.title)}', '${escJs(r.ch)}', 'reviews', ${idx})" class="btn btn-primary">📖 Xem ngay</button>
          <a href="${r.href}" target="_blank" class="btn btn-outline" title="Mở trong tab mới">↗</a>
          <a href="${r.pdf}" target="_blank" class="btn btn-outline" title="Mở chương sách giáo khoa PDF">📘 PDF</a>
        </div>
      </article>
    `).join('');
  }
  function filterReviews(f, btn) {
    document.querySelectorAll('#reviewFilters .filter-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    renderReviews(f);
  }

  // RENDER CHAPTER REVISIONS (1-TO-1 MIRROR BY PAPER)
  function renderRevisions(filter = 'ALL') {
    const grid = document.getElementById('revisionsGrid');
    const list = PORTAL_DATA.revisions
      .map((r, idx) => ({ r, idx }))
      .filter(({ r }) => filter === 'ALL' || r.paper === filter);
    grid.innerHTML = list.map(({ r, idx }) => `
      <article class="item-card">
        <div>
          <div class="item-meta">
            <span class="pill ${pillClass(r.paper)}">${escHtml(r.ch)} • ${escHtml(r.paper)} (${escHtml(r.level)})</span>
            <span class="grade-badge grade-neutral">${escHtml(r.format)}</span>
          </div>
          <div class="item-title">${escHtml(r.title)}</div>
          <div class="item-desc">${escHtml(r.desc)}</div>
        </div>
        <div class="item-actions">
          <button onclick="openInReader('${r.href}', '${escJs(r.title)}', '${escJs(r.tag)}', 'revisions', ${idx})" class="btn btn-primary">🧠 Ôn Chapter</button>
          <a href="${r.href}" target="_blank" class="btn btn-outline" title="Mở trong tab mới">↗</a>
          <button onclick="openInReader('${r.exam_href}', 'Đề Chương ${escJs(r.ch)}', '${escJs(r.ch)}')" class="btn btn-outline" title="Mở Đề Kho Câu Hỏi Chương này">📝 Đề</button>
        </div>
      </article>
    `).join('');
  }
  function filterRevisions(f, btn) {
    document.querySelectorAll('#revisionFilters .filter-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    renderRevisions(f);
  }

  // RENDER EXAMS (27 PER-CHAPTER + 16 MOCKS + 14 PAIRED LEGACY)
  function renderExams(filter = 'BY_CH_ALL') {
    const grid = document.getElementById('examsGrid');
    if (filter.startsWith('BY_CH_')) {
      const pFilter = filter.replace('BY_CH_', '');
      const list = PORTAL_DATA.chapterExams
        .map((e, idx) => ({ e, idx }))
        .filter(({ e }) => pFilter === 'ALL' || e.paper === pFilter);
      grid.innerHTML = list.map(({ e, idx }) => `
        <article class="item-card">
          <div>
            <div class="item-meta">
              <span class="pill ${pillClass(e.paper)}">${escHtml(e.ch)} • ${escHtml(e.paper)}</span>
              <span class="grade-badge grade-astar">${escHtml(e.q_label)} • ${escHtml(e.marks)}</span>
            </div>
            <div class="item-title">${escHtml(e.title)}</div>
            <div class="item-desc">${escHtml(e.desc)}</div>
          </div>
          <div class="item-actions">
            <button onclick="openInReader('${e.href}', '${escJs(e.title)}', '${escJs(e.code)}', 'chapterExams', ${idx})" class="btn btn-primary">📝 Mở Kho Đề</button>
            <a href="${e.href}" target="_blank" class="btn btn-outline" title="Mở trong tab mới">↗</a>
            <button onclick="openInReader('${e.rev_href}', 'Ôn tập ${escJs(e.ch)}', '${escJs(e.ch)}')" class="btn btn-outline" title="Mở bài Revision chương này">🧠 Ôn</button>
          </div>
        </article>
      `).join('');
      return;
    }

    const list = PORTAL_DATA.exams
      .map((e, idx) => ({ e, idx }))
      .filter(({ e }) => {
        if (filter === 'MOCK_SPECIAL') return e.cat === 'mock' || e.cat === 'special';
        if (filter === 'PAIRED_LEGACY') return e.cat === 'chapter';
        return true;
      });
    grid.innerHTML = list.map(({ e, idx }) => {
      let reportBtn = '';
      if (e.report) {
        if (e.report.endsWith('.txt')) {
          reportBtn = `<button onclick="openDoc('${e.report}', '${escJs(e.code + ' — Kết quả chấm')}')" class="btn btn-success">📊 Bài Chấm</button>`;
        } else {
          const label = e.code === 'MOCK-P2-FULL' ? '🔑 Mark Scheme' : '📊 Báo Cáo';
          reportBtn = `<button onclick="openInReader('${e.report}', '${escJs(label + ': ' + e.title)}', '${escJs(e.code)}')" class="btn btn-success">${label}</button>`;
        }
      }
      return `
        <article class="item-card">
          <div>
            <div class="item-meta">
              <span class="pill ${pillClass(e.paper)}">${escHtml(e.paper)} • ${escHtml(e.code)}</span>
              <span class="grade-badge ${gradeClass(e.grade)}">${e.status === 'graded' ? escHtml(e.score + ' • ' + e.grade) : escHtml(e.score)}</span>
            </div>
            <div class="item-title">${escHtml(e.title)}</div>
            <div class="item-desc">⏱️ Thời lượng: <strong>${escHtml(e.time)}</strong> &nbsp;|&nbsp; 🎯 Điểm tối đa: <strong>${escHtml(e.marks)}</strong> &nbsp;|&nbsp; 📅 ${escHtml(e.date)}</div>
          </div>
          <div class="item-actions">
            <button onclick="openInReader('${e.href}', '${escJs(e.title)}', '${escJs(e.code)}', 'exams', ${idx})" class="btn btn-primary">📝 Mở Đề Thi</button>
            <a href="${e.href}" target="_blank" class="btn btn-outline" title="Mở trong tab mới">↗</a>
            ${reportBtn}
          </div>
        </article>
      `;
    }).join('');
  }
  function filterExams(f, btn) {
    document.querySelectorAll('#examFilters .filter-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    renderExams(f);
  }

  // RENDER LABS, SIMULATORS & HOMEWORK
  function renderLabs(filter = 'ALL') {
    const grid = document.getElementById('labsGrid');
    const list = PORTAL_DATA.labs
      .map((l, idx) => ({ l, idx }))
      .filter(({ l }) => filter === 'ALL' || l.cat === filter);
    grid.innerHTML = list.map(({ l, idx }) => {
      const isPdf = l.href.endsWith('.pdf');
      return `
        <article class="item-card">
          <div>
            <div class="item-meta">
              <span class="pill ${pillClass(l.paper)}">${escHtml(l.tag)}</span>
              <span class="grade-badge grade-neutral">${escHtml(l.format)}</span>
            </div>
            <div class="item-title">${escHtml(l.title)}</div>
            <div class="item-desc">${escHtml(l.desc)}</div>
          </div>
          <div class="item-actions">
            ${isPdf
              ? `<a href="${l.href}" target="_blank" class="btn btn-primary">📄 Mở PDF Ch 1</a>`
              : `<button onclick="openInReader('${l.href}', '${escJs(l.title)}', '${escJs(l.tag)}', 'labs', ${idx})" class="btn btn-primary">🛠️ Mở Lab</button>
                 <a href="${l.href}" target="_blank" class="btn btn-outline" title="Mở trong tab mới">↗</a>`}
            ${l.href2 ? `<a href="${l.href2}" target="_blank" class="btn btn-outline">${isPdf ? '📄 Ch 2 PDF' : '🌐 Bản EN'}</a>` : ''}
          </div>
        </article>
      `;
    }).join('');
  }
  function filterLabs(f, btn) {
    document.querySelectorAll('#labFilters .filter-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    renderLabs(f);
  }

  // RENDER REPORTS
  function renderReportRow(s) {
    const pctColor = s.pct >= 80 ? 'var(--success)' : (s.pct >= 65 ? 'var(--primary)' : 'var(--warning)');
    return `
      <div class="report-row">
        <div class="report-score-box">
          <div class="report-pct" style="color:${pctColor}">${s.pct}%</div>
          <div class="report-raw">${s.score} / ${s.max}m</div>
          <div style="margin-top:5px;"><span class="grade-badge ${gradeClass(s.grade)}">GRADE ${escHtml(s.grade)}</span></div>
        </div>
        <div class="report-info">
          <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:5px;">
            <span class="pill ${pillClass(s.paper)}">${escHtml(s.paper)}</span>
            <span class="mono" style="font-size:12px;color:var(--text-muted);">📅 ${escHtml(s.date)} • ${escHtml(s.source)}</span>
          </div>
          <h4>${escHtml(s.title)}</h4>
          <p>${escHtml(s.summary)}</p>
        </div>
        <div class="report-links">
          ${s.html_report ? `<button onclick="openInReader('${s.html_report}', '${escJs(s.title)}', 'Báo cáo ${escJs(s.date)}')" class="btn btn-primary">📊 Xem Báo Cáo HTML</button>` : ''}
          ${s.txt_report ? `<button onclick="openDoc('${s.txt_report}', '${escJs('Nhận xét Giám khảo — ' + s.title)}')" class="btn ${s.html_report ? 'btn-outline' : 'btn-primary'}">📄 Bản Chấm (.txt)</button>` : ''}
          <div style="display:flex;gap:6px;">
            ${s.submission ? `<button onclick="openDoc('${s.submission}', '${escJs('Bài làm học sinh — ' + s.date)}')" class="btn btn-outline" style="flex:1;padding:6px 9px;font-size:11.5px;">✍️ Bài Nộp</button>` : ''}
            <button onclick="openInReader('${s.exam_link}', '${escJs('Đề thi — ' + s.title)}', '${escJs(s.paper)}')" class="btn btn-outline" style="flex:1;padding:6px 9px;font-size:11.5px;">📝 Đề Thi</button>
          </div>
        </div>
      </div>
    `;
  }

  function renderReports(filter = 'ALL') {
    const execGrid = document.getElementById('execReportsGrid');
    execGrid.innerHTML = PORTAL_DATA.summaryReports.map(r => {
      if (r.is_md) {
        return `
          <article class="item-card">
            <div>
              <div class="item-meta"><span class="pill pill-all">${escHtml(r.badge)}</span></div>
              <div class="item-title">${escHtml(r.title)}</div>
              <div class="item-desc">${escHtml(r.desc)}</div>
            </div>
            <div class="item-actions">
              <button onclick="openDoc('${r.href}', 'Bảng Theo Dõi Tiến Độ Toàn Diện 9618')" class="btn btn-primary">📋 Tiến Độ Chung</button>
              <button onclick="openDoc('${r.href2}', 'Sổ Tay Luyện Đề & Phân Tích Lỗi Sai')" class="btn btn-outline">🎯 Sổ Tay Lỗi Sai</button>
            </div>
          </article>
        `;
      }
      return `
        <article class="item-card">
          <div>
            <div class="item-meta"><span class="pill pill-p1">${escHtml(r.badge)}</span></div>
            <div class="item-title">${escHtml(r.title)}</div>
            <div class="item-desc">${escHtml(r.desc)}</div>
          </div>
          <div class="item-actions">
            <button onclick="openInReader('${r.href}', '${escJs(r.title)}', '${escJs(r.badge)}')" class="btn btn-primary">📊 Mở Báo Cáo</button>
            <a href="${r.href}" target="_blank" class="btn btn-outline" title="Mở trong tab mới">↗</a>
            ${r.pdf ? `<a href="${r.pdf}" target="_blank" class="btn btn-outline">📥 PDF</a>` : ''}
          </div>
        </article>
      `;
    }).join('');

    const list = PORTAL_DATA.gradedSessions.filter(s => {
      if (filter === 'ALL') return true;
      if (filter === 'HTML') return !!s.html_report;
      return s.paper === filter;
    });
    document.getElementById('reportsTimeline').innerHTML = list.map(renderReportRow).join('');
    document.getElementById('latestReportsPreview').innerHTML = PORTAL_DATA.gradedSessions.slice(0, 5).map(renderReportRow).join('');
  }
  function filterReports(f, btn) {
    document.querySelectorAll('#reportFilters .filter-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    renderReports(f);
  }

  // RENDER RESOURCES
  function renderResources() {
    const R = PORTAL_DATA.resources;
    document.getElementById('fullBookBtn').href = R.full_book_pdf;

    document.getElementById('resourceHubCards').innerHTML = [
      {
        tag: 'Paper 4 • Python Hub', cls: 'pill-p4',
        title: 'Python Practical Hub (29 Đề Paper 4 + 44 Bài SGK)',
        desc: 'Tách riêng toàn bộ 29 đề code Python Paper 4 2021–2026 (87 câu + đáp án MS chuẩn 4-space) và 44 bài thực hành SGK (Ch 14–27), kèm code starter & cheatsheet.',
        btn1: `<button onclick="openInReader('${R.python_paper4}', 'Kho Đề Code Python Paper 4 (29 Đề • 87 Câu)', 'Paper 4')" class="btn btn-primary">🐍 Kho 29 Đề P4 (87 Câu)</button>`,
        btn2: `<button onclick="openInReader('${R.python_textbook}', 'Bài Tập Code Python Theo SGK (44 Mục)', 'SGK Ch 14–27')" class="btn btn-outline">📘 44 Bài SGK</button> <button onclick="openInReader('${R.python_hub}', 'Python Practical Learning Hub', 'Python Hub')" class="btn btn-outline">🏠 Hub</button> <button onclick="openInReader('${R.python_cheatsheet}', 'Python Cheatsheet 29 Chapters', 'Cheatsheet')" class="btn btn-outline">⚡ Cheatsheet</button>`
      },
      {
        tag: 'Official Cambridge 2026', cls: 'pill-p2',
        title: '2026 Pseudocode Guide for Teachers & Rules',
        desc: 'Tài liệu quy chuẩn cú pháp Pseudocode chính thức của Cambridge áp dụng cho kỳ thi 2026 cùng bộ quy tắc từ khóa chấm thi.',
        btn1: `<a href="${R.pseudocode_pdf}" target="_blank" class="btn btn-primary">📕 Pseudocode PDF</a>`,
        btn2: `<button onclick="openDoc('${R.ms_keywords}', 'Master Keywords & Mark Scheme Rules')" class="btn btn-outline">🔑 Barem Rules</button>`
      },
      {
        tag: 'Structured Question Bank', cls: 'pill-p1',
        title: 'Ngân Hàng Câu Hỏi Phân Loại & Phân Tích 2021–2026',
        desc: 'Hệ thống bóc tách toàn bộ câu hỏi Past Papers sang JSON/Markdown theo từng Paper, năm thi và thống kê tần suất ra đề.',
        btn1: `<button onclick="openDoc('${R.past_analysis}', 'Phân tích Past Papers 2021–2026')" class="btn btn-primary">📈 Phân Tích Đề</button>`,
        btn2: `<button onclick="openDoc('${R.qb_index}', 'Question Bank Master Index')" class="btn btn-outline">🗂️ Chỉ Mục QB</button>`
      }
    ].map(c => `
      <article class="item-card">
        <div>
          <div class="item-meta"><span class="pill ${c.cls}">${escHtml(c.tag)}</span></div>
          <div class="item-title">${escHtml(c.title)}</div>
          <div class="item-desc">${escHtml(c.desc)}</div>
        </div>
        <div class="item-actions">${c.btn1}${c.btn2}</div>
      </article>
    `).join('');

    document.getElementById('chapterPdfGrid').innerHTML = R.chapters_pdf.map((href, idx) =>
      `<a href="${href}" target="_blank" class="ch-pdf-link">📘 Chapter ${idx + 1}</a>`
    ).join('');

    renderPastPapers();
  }

  function renderPastPapers() {
    const yrFilter = document.getElementById('ppYear').value;
    const pFilter = document.getElementById('ppPaper').value;
    const pairs = {};

    Object.entries(PORTAL_DATA.pastPapers).forEach(([yr, files]) => {
      if (yrFilter !== 'ALL' && yr !== yrFilter) return;
      files.forEach(fn => {
        const m = fn.match(/^9618_([sw]\d{2})_(qp|ms)_(\d{2})\.pdf$/);
        if (!m) return;
        const [_, series, kind, code] = m;
        if (pFilter !== 'ALL' && !code.startsWith(pFilter)) return;
        const key = `${yr}_${series}_${code}`;
        if (!pairs[key]) pairs[key] = { yr, series, code };
        pairs[key][kind] = `question%20paper%20%26%20mark%20scheme/${yr}/${fn}`;
      });
    });

    const items = Object.values(pairs).sort((a, b) => b.yr.localeCompare(a.yr) || a.series.localeCompare(b.series) || a.code.localeCompare(b.code));
    document.getElementById('pastPapersGrid').innerHTML = items.map(it => {
      const season = it.series.startsWith('s') ? 'Summer' : 'Winter';
      return `
        <div class="pp-item">
          <div>
            <strong class="mono">9618/${it.code}</strong>
            <div style="font-size:11.5px;color:var(--text-muted);">${season} 20${it.series.slice(1)}</div>
          </div>
          <div class="pp-links">
            ${it.qp ? `<a href="${it.qp}" target="_blank" class="pp-qp" title="Question Paper">QP</a>` : ''}
            ${it.ms ? `<a href="${it.ms}" target="_blank" class="pp-ms" title="Mark Scheme">MS</a>` : ''}
          </div>
        </div>
      `;
    }).join('');
  }

  // GLOBAL SEARCH
  function runGlobalSearch(q) {
    const query = q.trim().toLowerCase();
    const banner = document.getElementById('searchBanner');
    const panel = document.getElementById('searchResultsPanel');
    const grid = document.getElementById('searchResultsGrid');

    if (!query) {
      banner.classList.remove('active');
      panel.style.display = 'none';
      document.querySelectorAll('.tab-panel').forEach(p => {
        p.classList.toggle('active', p.id === 'panel-' + currentTab);
      });
      return;
    }

    closeReader(false);
    document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
    banner.classList.add('active');
    panel.style.display = 'block';
    document.getElementById('searchQueryLabel').textContent = `"${q.trim()}"`;

    const hits = [];
    PORTAL_DATA.reviews.forEach((r, idx) => {
      if ((r.ch + ' ' + r.title + ' ' + r.vi + ' ' + r.paper).toLowerCase().includes(query)) {
        hits.push({ badge: `Review • ${r.ch}`, cls: pillClass(r.paper), title: r.title, desc: r.vi, href: r.href, listKey: 'reviews', idx, btn: '📖 Mở Review' });
      }
    });
    PORTAL_DATA.revisions.forEach((r, idx) => {
      if ((r.ch + ' ' + r.tag + ' ' + r.title + ' ' + r.desc + ' ' + r.paper).toLowerCase().includes(query)) {
        hits.push({ badge: `Revision • ${r.ch}`, cls: pillClass(r.paper), title: r.title, desc: r.desc, href: r.href, listKey: 'revisions', idx, btn: '🧠 Mở Revision' });
      }
    });
    PORTAL_DATA.chapterExams.forEach((e, idx) => {
      if ((e.ch + ' ' + e.code + ' ' + e.title + ' ' + e.desc + ' ' + e.paper).toLowerCase().includes(query)) {
        hits.push({ badge: `Đề Chương • ${e.ch} (${e.q_label})`, cls: pillClass(e.paper), title: e.title, desc: e.desc, href: e.href, listKey: 'chapterExams', idx, btn: '📝 Mở Kho Đề' });
      }
    });
    PORTAL_DATA.labs.forEach((l, idx) => {
      if ((l.tag + ' ' + l.title + ' ' + l.desc + ' ' + l.paper).toLowerCase().includes(query)) {
        hits.push({ badge: `Lab • ${l.tag}`, cls: pillClass(l.paper), title: l.title, desc: l.desc, href: l.href, listKey: l.href.endsWith('.pdf') ? null : 'labs', idx, btn: '🛠️ Mở Lab' });
      }
    });
    PORTAL_DATA.exams.forEach((e, idx) => {
      if ((e.code + ' ' + e.title + ' ' + e.paper + ' ' + e.score + ' ' + e.date).toLowerCase().includes(query)) {
        hits.push({ badge: `Exam • ${e.code}`, cls: pillClass(e.paper), title: e.title, desc: `${e.marks} • ${e.time} • Kết quả: ${e.score}`, href: e.href, listKey: 'exams', idx, btn: '📝 Mở Đề Thi' });
      }
    });
    PORTAL_DATA.gradedSessions.forEach(s => {
      if ((s.title + ' ' + s.summary + ' ' + s.date + ' ' + s.grade + ' ' + s.paper).toLowerCase().includes(query)) {
        hits.push({
          badge: `Báo cáo • ${s.date} (${s.pct}% ${s.grade})`,
          cls: pillClass(s.paper),
          title: s.title,
          desc: s.summary,
          href: s.html_report || s.txt_report,
          isTxt: !s.html_report,
          btn: '📊 Xem Báo Cáo'
        });
      }
    });

    document.getElementById('searchCountLabel').textContent = hits.length;
    grid.innerHTML = hits.length ? hits.map(h => `
      <article class="item-card">
        <div>
          <div class="item-meta"><span class="pill ${h.cls}">${escHtml(h.badge)}</span></div>
          <div class="item-title">${escHtml(h.title)}</div>
          <div class="item-desc">${escHtml(h.desc)}</div>
        </div>
        <div class="item-actions">
          ${h.isTxt
            ? `<button onclick="openDoc('${h.href}', '${escJs(h.title)}')" class="btn btn-primary">${h.btn}</button>`
            : h.href.endsWith('.pdf')
              ? `<a href="${h.href}" target="_blank" class="btn btn-primary">${h.btn}</a>`
              : `<button onclick="openInReader('${h.href}', '${escJs(h.title)}', '${escJs(h.badge)}', ${h.listKey ? `'${h.listKey}'` : 'null'}, ${h.idx ?? -1})" class="btn btn-primary">${h.btn}</button>
                 <a href="${h.href}" target="_blank" class="btn btn-outline" title="Mở trong tab mới">↗</a>`}
        </div>
      </article>
    `).join('') : `<p style="color:var(--text-muted);grid-column:1/-1;">Không tìm thấy tài liệu nào khớp với từ khóa này.</p>`;
  }

  function clearSearch(restoreTab = true) {
    const inp = document.getElementById('globalSearch');
    inp.value = '';
    if (restoreTab) runGlobalSearch('');
    else {
      document.getElementById('searchBanner').classList.remove('active');
      document.getElementById('searchResultsPanel').style.display = 'none';
    }
  }

  // CHARTS
  let trajectoryChart, gradeChart;
  function initCharts() {
    const chrono = [...PORTAL_DATA.gradedSessions].reverse();
    const labels = chrono.map(s => s.date.slice(0, 5) + ' (' + s.paper + ')');
    const scores = chrono.map(s => s.pct);

    const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    const gridColor = isDark ? 'rgba(148,163,184,0.16)' : 'rgba(148,163,184,0.25)';
    const tickColor = isDark ? '#cbd5e1' : '#334155';

    if (trajectoryChart) trajectoryChart.destroy();
    trajectoryChart = new Chart(document.getElementById('scoreTrajectoryChart'), {
      type: 'line',
      data: {
        labels,
        datasets: [
          {
            label: '% Điểm đạt được',
            data: scores,
            borderColor: '#2563eb',
            backgroundColor: 'rgba(37, 99, 235, 0.14)',
            borderWidth: 3,
            pointRadius: 4.5,
            pointHoverRadius: 7,
            pointBackgroundColor: chrono.map(s => s.pct >= 80 ? '#10b981' : (s.pct >= 66 ? '#2563eb' : '#f59e0b')),
            fill: true,
            tension: 0.28
          },
          {
            label: 'Chuẩn Grade A (66%)',
            data: chrono.map(() => 66),
            borderColor: '#10b981',
            borderWidth: 1.5,
            borderDash: [6, 5],
            pointRadius: 0,
            fill: false
          },
          {
            label: 'Sàn Mục Tiêu Grade C (51%)',
            data: chrono.map(() => 51),
            borderColor: '#f59e0b',
            borderWidth: 1.5,
            borderDash: [4, 4],
            pointRadius: 0,
            fill: false
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { labels: { color: tickColor, boxWidth: 14, font: { size: 12 } } },
          tooltip: {
            callbacks: {
              afterLabel: ctx => {
                if (ctx.datasetIndex !== 0) return '';
                const s = chrono[ctx.dataIndex];
                return `${s.title}\nĐiểm: ${s.score}/${s.max} (Grade ${s.grade})`;
              }
            }
          }
        },
        scales: {
          y: { min: 35, max: 105, ticks: { color: tickColor, callback: v => v + '%' }, grid: { color: gridColor } },
          x: { ticks: { color: tickColor, maxRotation: 45, minRotation: 35, font: { size: 10.5 } }, grid: { display: false } }
        }
      }
    });

    const counts = { 'A*': 0, 'A': 0, 'B': 0, 'C+ / C': 0 };
    PORTAL_DATA.gradedSessions.forEach(s => {
      if (s.grade === 'A*') counts['A*']++;
      else if (s.grade === 'A') counts['A']++;
      else if (s.grade === 'B') counts['B']++;
      else counts['C+ / C']++;
    });

    if (gradeChart) gradeChart.destroy();
    gradeChart = new Chart(document.getElementById('gradeDistChart'), {
      type: 'doughnut',
      data: {
        labels: ['Grade A* (Xuất sắc)', 'Grade A (Giỏi)', 'Grade B (Khá)', 'Grade C+ / C (Đạt chuẩn)'],
        datasets: [{
          data: [counts['A*'], counts['A'], counts['B'], counts['C+ / C']],
          backgroundColor: ['#10b981', '#2563eb', '#f59e0b', '#64748b'],
          borderWidth: 0,
          hoverOffset: 6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '64%',
        plugins: {
          legend: { position: 'bottom', labels: { color: tickColor, padding: 14, font: { size: 12 } } }
        }
      }
    });
  }

  // THEME TOGGLE
  function toggleTheme() {
    const cur = document.documentElement.getAttribute('data-theme');
    const next = cur === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('cs9618_theme', next);
    document.getElementById('themeIcon').textContent = next === 'dark' ? '☀️' : '🌙';
    document.getElementById('themeLabel').textContent = next === 'dark' ? 'Sáng' : 'Tối';
    initCharts();
  }

  // INIT
  document.addEventListener('DOMContentLoaded', () => {
    const savedTheme = localStorage.getItem('cs9618_theme');
    if (savedTheme === 'dark') {
      document.documentElement.setAttribute('data-theme', 'dark');
      document.getElementById('themeIcon').textContent = '☀️';
      document.getElementById('themeLabel').textContent = 'Sáng';
    }

    renderSidebarQuickJump();
    renderReviews();
    renderRevisions();
    renderExams('BY_CH_ALL');
    renderLabs();
    renderReports();
    renderResources();
    initCharts();

    const searchInput = document.getElementById('globalSearch');
    searchInput.addEventListener('input', e => runGlobalSearch(e.target.value));
    document.addEventListener('keydown', e => {
      if (e.key === '/' && document.activeElement !== searchInput) {
        e.preventDefault();
        searchInput.focus();
      } else if (e.key === 'Escape') {
        closeModal();
        closeMobileSidebar();
        if (document.activeElement === searchInput) {
          clearSearch();
          searchInput.blur();
        }
      }
    });
  });
</script>
</body>
</html>
'''


def main():
    out_html = HTML_TEMPLATE.replace("__PORTAL_DATA_JSON__", json.dumps(data_payload, ensure_ascii=False))
    out_path = os.path.join(WORKSPACE, "index.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_html)
    print(f"Successfully generated {out_path} ({len(out_html)//1024} KB)")
    print(
        f"Verified: {len(chapter_reviews)} reviews, {len(revisions)} revisions, "
        f"{len(chapter_exams)} chapter exams, {len(exams)} legacy/mock exams, {len(labs)} labs, "
        f"{len(graded_sessions)} graded sessions, "
        f"{sum(len(v) for v in past_papers.values())} past papers."
    )


if __name__ == "__main__":
    main()
