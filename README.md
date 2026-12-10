# 🎓 Cambridge International AS & A Level Computer Science (9618) — Learning & Teaching Portal

> **Học sinh:** Mai Đăng Thành  
> **Dashboard trực tuyến (GitHub Pages):** [`https://quando610.github.io/A_Level_CS/`](https://quando610.github.io/A_Level_CS/) (hoặc mở trực tiếp [`index.html`](./index.html))

---

## 🌟 Tổng Quan Thành Tích & Lộ Trình

| Phân hệ (Paper) | Phạm vi Chương | Trạng thái | Kết quả nổi bật |
| :--- | :--- | :---: | :--- |
| **Paper 1 — Theory Fundamentals** | Chapters 1 – 10 | 🟢 **ĐÃ PASS** | **52 / 75 Marks (69.3% • Grade A)** |
| **Paper 2 — Problem-Solving & Programming** | Chapters 11 – 15 | 🟢 **ĐÃ PASS** | **67 / 75 Marks (89.3% • Grade A\*)** |
| **Tổng kết AS Level (P1 + P2)** | Chapters 1 – 15 | 🏆 **GRADE A** | **119 / 150 Marks (79.3%)** |
| **Paper 3 — Advanced Theory (A Level)** | Chapters 16 – 23 | 🟢 **ĐÃ THI & CHẤM** | Ch 16–17: **88% (A\*)** • Ch 18–19: **70% (B)** • Ch 20–21: **90.7% (A\*)** • Ch 22–23: **76% (A)** |
| **Part 4 — Further Programming Skills** | Chapters 24 – 29 | 🟢 **FULL SÁCH (29/29)** | Ch 24–25: **76.0% (Grade A)** • Ch 26–29 (Files/Exceptions, OOP, Low-Level & Prolog): **Hoàn thành đủ Review, Revision & Exam Bank** |

---

## 🗂️ Cấu Trúc Dự Án & Giao Diện Left Slidebar (`index.html`)

1. **`index.html` — Dashboard với Left Slidebar Menu & Embedded Reader:**
   - **Slidebar Menu bên trái** đóng/mở linh hoạt (hỗ trợ cả Desktop full-screen giảng dạy & Mobile drawer), phân cấp 6 khu vực rõ ràng trọn bộ 29 chương: **Chapter Reviews (29)**, **Chapter Revisions (29 — P1–P4)**, **Bài Thi Exam (29 đề theo chương + 30 Mocks/Legacy)**, **Labs, Simulators & Bài Tập (17)**, **Báo Cáo Chấm Bài (20)**, **Kho Đề & Python**, kèm danh sách **Mở Nhanh Chương 1–29** (chuyển đổi tức thì 3 chế độ Review / Revision / Đề chương).
   - **Embedded Reader:** Mở bài giảng, Revision, Đề thi hoặc Báo cáo ngay cạnh thanh Slidebar với nút chuyển **Bài trước / Bài kế tiếp**.
   - Biểu đồ phong độ qua **20 đợt kiểm tra**, tìm kiếm tức thì (`/`), chế độ Sáng/Tối (Light/Dark Mode) và trình đọc Markdown/TXT tích hợp.
2. **[`chapter_reviews/`](./chapter_reviews/) — Bài Giảng Chuyên Sâu Từng Chương (29 bài HTML):**
   - Bao phủ **trọn bộ từ Chapter 1 đến Chapter 29** (hết SGK Hodder Cambridge 9618), chia đều theo **Paper 1–4**, chuẩn hóa font `Inter`/`JetBrains Mono`, độ tương phản WCAG, bảng cuộn ngang responsive và sơ đồ SVG rõ nét.
3. **[`revisions/by_chapter/`](./revisions/by_chapter/) — Chapter Revisions Riêng Từng Chương (29 bộ 4-Tab Light Theme):**
   - Tách toàn bộ từ **Chapter 01** đến **Chapter 29** (chia theo **Paper 1–4** y hệt Chapter Reviews), thống nhất 100% giao diện Sáng học thuật với 4 tab chuẩn: **Core Blueprint & Keywords**, **Matrices/Formulas/Visuals**, **Examiner Traps & Case Studies**, và **Oral Flashcards** tương tác. Các file gốc theo cặp chương cũ vẫn được giữ nguyên tại [`revisions/`](./revisions/).
4. **[`exam/by_chapter/`](./exam/by_chapter/) & [`exam/`](./exam/) — Kho Đề Theo Từng Chương (29 đề) & Full Mocks (30 đề):**
   - **29 Đề Kho Câu Hỏi Theo Chương (Ch 01–Ch 29):** Gom câu hỏi Past Papers (2021–2026) khớp **100% Mark Scheme chính thức**, tích hợp bộ lọc Năm/Paper, tìm kiếm từ khóa, bấm giờ, tự lưu bài làm, xuất `.txt` và mở trang QP/MS PDF gốc.
   - **30 Đề Thi Tổng Hợp & Cặp Chương Cũ (`exam/`):** 9 Daily & Homework Full Mocks (75 Marks), 7 Grand Master / Paper 3 2026 Series / Trace Workout, và 14 đề cặp chương đã chấm điểm.
5. **[`practice/`](./practice/) — Labs, Simulators, Bài Tập & Playbooks (17 tài liệu tính cả Python Hub):**
   - Tách riêng khỏi Revision: trình mô phỏng **SQL Sandbox**, **CPU/RAM Assembly Trace Simulator**, **Structure Charts Visualizer**, **Pseudocode vs Python Lab**, **10 SQL Drills**, **Thần Chú & Dàn Ý Ch 26–27**, **Flashcards Barem 9618**, **Kho Đề Code Python Paper 4 (29 đề / 87 câu 2021–2026)** và **44 Bài SGK Python (Ch 14–27)**.
6. **[`MaiDangThanh/reports/`](./MaiDangThanh/reports/) & Trackers — Báo Cáo Chấm Bài Chi Tiết (20 đợt):**
   - Báo cáo đồ họa HTML & bản chấm giám khảo `.txt` cho từng lần nộp bài (tới 07/12/2026).
   - [`AS_9618_Progress_Tracker.md`](./AS_9618_Progress_Tracker.md) & [`AS_9618_Exam_Practice_and_Error_Tracker.md`](./AS_9618_Exam_Practice_and_Error_Tracker.md).
7. **[`python/`](./python/), [`book/`](./book/), [`question paper & mark scheme/`](./question%20paper%20%26%20mark%20scheme/) & [`question_bank/`](./question_bank/):**
   - **[`python/index.html`](./python/index.html) — Python Practical Learning Hub:** Tách riêng trọn bộ tài liệu code Python gồm **[`paper4_practice_bank.html`](./python/paper4_practice_bank.html)** (tất cả 29 đề thi Paper 4 2021–2026 / 87 câu OOP, ADTs, Recursion, Files, Search/Sort kèm IDE trực tiếp & 100% đáp án Python Mark Scheme), **[`textbook_python_tasks.html`](./python/textbook_python_tasks.html)** (44 mục TASK & Exam-style Python trong SGK Ch 14, 23, 24, 26, 27), Cheatsheet & Day 1 Drills.
   - SGK 29 chương PDF, 248 đề thi & đáp án chính thức (2021–2026), chỉ mục [`questions_by_chapter.json`](./question_bank/json/questions_by_chapter.json), [`python_practice_index.json`](./question_bank/json/python_practice_index.json) và các script sinh tự động tại [`scripts/`](./scripts/).
