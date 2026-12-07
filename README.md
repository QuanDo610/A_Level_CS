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
| **Part 4 — Further Programming Skills** | Chapters 24 – 29 | 🚀 **ĐANG TRIỂN KHAI** | Ch 24–25: **76.0% (Grade A)** • Ch 26–27 (Files, Exceptions & OOP): **Đã bàn giao Review, Revision & Exam** |

---

## 🗂️ Cấu Trúc Dự Án & Giao Diện Left Slidebar (`index.html`)

1. **`index.html` — Dashboard với Left Slidebar Menu & Embedded Reader:**
   - **Slidebar Menu bên trái** đóng/mở linh hoạt (hỗ trợ cả Desktop full-screen giảng dạy & Mobile drawer), phân cấp rõ các mục: **Chapter Reviews**, **Revisions & Labs**, **Bài Thi Exam**, **Báo Cáo Chấm Bài**, **Kho Đề & Python**, kèm danh sách **Mở Nhanh Bài Giảng (Ch 1–27)**.
   - **Embedded Reader:** Mở bài giảng, Revision, Đề thi hoặc Báo cáo ngay cạnh thanh Slidebar với nút chuyển **Bài trước / Bài kế tiếp**.
   - Biểu đồ phong độ qua **20 đợt kiểm tra**, tìm kiếm tức thì (`/`), chế độ Sáng/Tối (Light/Dark Mode) và trình đọc Markdown/TXT tích hợp.
2. **[`chapter_reviews/`](./chapter_reviews/) — Bài Giảng Chuyên Sâu Từng Chương (28 bài HTML):**
   - Bao phủ toàn bộ từ **Chapter 1** đến **Chapter 27** theo sát SGK Cambridge 9618, đã chuẩn hóa font `Inter`/`JetBrains Mono`, độ tương phản WCAG, bảng cuộn ngang responsive và sơ đồ SVG rõ nét.
3. **[`revisions/`](./revisions/) & [`practice/`](./practice/) — Master Revisions & Phòng Lab Tương Tác (27 tài liệu):**
   - 14 bộ Master Revision theo cặp chương (Ch 1–2 đến Ch 26–27) + Đại cẩm nang Paper 3.
   - Trình mô phỏng **SQL Sandbox**, **CPU/RAM Assembly Trace Simulator**, **Structure Charts Visualizer**, **Pseudocode vs Python Guide** và **Flashcards vấn đáp Mark Scheme**.
4. **[`exam/`](./exam/) — Phòng Luyện Đề Thi Bấm Giờ (30 đề HTML):**
   - 14 đề Master Exam theo chương (Ch 1–2 đến Ch 26–27).
   - 9 đề Daily & Homework Full Mock chuẩn 75 Marks.
   - 7 đề đặc biệt: Grand Mock P1/P2, Grand Master Hardest Questions P1/P2, Special Trace Workout & Paper 3 Master Revision (2026 Series).
5. **[`MaiDangThanh/reports/`](./MaiDangThanh/reports/) & Trackers — Báo Cáo Chấm Bài Chi Tiết (20 đợt):**
   - Báo cáo đồ họa HTML & bản chấm giám khảo `.txt` cho từng lần nộp bài (tới 07/12/2026).
   - [`AS_9618_Progress_Tracker.md`](./AS_9618_Progress_Tracker.md) & [`AS_9618_Exam_Practice_and_Error_Tracker.md`](./AS_9618_Exam_Practice_and_Error_Tracker.md).
6. **[`python/`](./python/), [`book/`](./book/), [`question paper & mark scheme/`](./question%20paper%20%26%20mark%20scheme/) & [`question_bank/`](./question_bank/):**
   - Python Learning Hub (Paper 4), trọn bộ SGK tách lẻ 29 chương PDF, 248 đề thi & đáp án chính thức Cambridge (2021–2026) và ngân hàng câu hỏi JSON/Markdown.
