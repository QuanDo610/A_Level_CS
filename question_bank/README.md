# 🏛️ CAMBRIDGE 9618 QUESTION BANK & PROMPT ENGINE
> **Hệ thống Ngân hàng Đề thi & Barem chấm điểm chính thức Cambridge AS & A Level Computer Science (9618)**
> Giai đoạn: **2021 – 2026** | Tổng cộng: **118 bộ đề hoàn chỉnh** (236 hợp phần QP & MS).

---

## 📂 1. Cấu Trúc Hệ Thống Ngân Hàng Đề

```
question_bank/
├── README.md                           <- Tài liệu tổng quan & hướng dẫn sử dụng
├── INDEX.md                            <- Danh mục 118 đề thi có liên kết trực tiếp
├── PROMPT_RECIPES.md                   <- Tuyển tập Prompt mẫu tạo đề & tổng hợp ôn tập
├── json/                               <- Dành cho Lập trình, Lọc tự động & RAG Pipeline
│   ├── question_bank_master.json       <- Toàn bộ 118 đề thi (gần 4MB text sạch)
│   ├── paper1_theory_fundamentals.json <- 30 đề Paper 1 (Lý thuyết AS)
│   ├── paper2_problem_solving_programming.json <- 30 đề Paper 2 (Thuật toán & Pseudocode AS)
│   ├── paper3_advanced_theory.json     <- 29 đề Paper 3 (Lý thuyết nâng cao A-Level)
│   └── paper4_practical.json           <- 29 đề Paper 4 (Lập trình thực hành A-Level)
└── markdown/                           <- Dành cho Đọc trực tiếp & Copy vào Prompt AI
    ├── by_year/                        <- Phân loại theo từng năm (2021 -> 2026)
    │   ├── 2021/ ... 2026/
    └── by_paper/                       <- Phân loại theo từng Paper (1, 2, 3, 4)
        ├── Paper_1_Theory_Fundamentals/
        ├── Paper_2_Problem_Solving_and_Programming/
        ├── Paper_3_Advanced_Theory/
        └── Paper_4_Practical/
```

---

## ⚖️ 2. So Sánh Thế Mạnh Các Định Dạng (MD vs JSON vs TXT)

| Tiêu chí | 📄 Markdown (`.md`) | 🗄️ JSON (`.json`) | 📝 Plain Text (`.txt`) |
| :--- | :--- | :--- | :--- |
| **Độ thân thiện khi đọc (Human Readability)** | ⭐⭐⭐⭐⭐ **Tốt nhất**. Trình bày bảng, đề mục, code block Pseudocode, in đậm từ khóa chuẩn xác. Đọc trên IDE hoặc Preview cực dễ chịu. | ⭐⭐ Khó đọc trực tiếp vì có nhiều ký tự escape (`\n`, `\"`, dấu ngoặc lồng nhau). Cần tool viewer. | ⭐⭐⭐ Dễ mở nhưng vỡ cấu trúc bảng biểu, mất phân cấp đề mục. |
| **Dùng làm Prompt cho AI tạo đề mới (Prompting)** | ⭐⭐⭐⭐⭐ **VÔ ĐỊCH KHI CHAT & TẠO ĐỀ THỦ CÔNG**. Các mô hình (Gemini, Claude, GPT) xử lý Markdown tự nhiên nhất, hiểu ngay đề bài + barem điểm mà không tốn token thừa. | ⭐⭐⭐⭐ Tối ưu tuyệt đối cho **Lập trình tự động / API**. Nhưng khi copy paste vào Chatbox thì hơi cồng kềnh. | ⭐⭐ Kém. AI khó phân định ranh giới giữa câu hỏi, điểm số và tiêu chí chấm. |
| **Tốc độ Tổng hợp & Lọc theo yêu cầu (Synthesis / Filtering)** | ⭐⭐⭐ Đọc lướt nhanh bằng mắt. Nếu muốn lọc bằng code thì cần parse heading/regex. | ⭐⭐⭐⭐⭐ **VÔ ĐỊCH VỀ TỐC ĐỘ TỰ ĐỘNG HÓA**. Chạy script Python 2 giây lọc ngay: *"Lấy tất cả câu hỏi Paper 2 từ 2024-2026"*. | ⭐ Khó bóc tách tự động, chỉ grep được từ khóa thô. |
| **Giữ nguyên chuẩn Pseudocode 9618** | ⭐⭐⭐⭐⭐ Giữ chuẩn thụt lề, cú pháp `FUNCTION`, `DECLARE`, `WHILE...ENDWHILE` trong code block. | ⭐⭐⭐ Giữ được trong chuỗi string, nhưng cần render lại trước khi in ra đề thi. | ⭐⭐ Dễ bị dính dòng, mất định dạng khối lệnh. |

---

## 🎯 3. Khi Nào Dùng Định Dạng Nào Để Đạt Hiệu Quả Tối Đa?

### 🚀 TRƯỜNG HỢP 1: Bạn muốn dùng Prompt để tạo đề thi mới ngay lập tức
👉 **DÙNG FILE MARKDOWN (`.md`)**
* **Cách làm:** Mở file đề tương ứng trong `markdown/by_paper/` hoặc `markdown/by_year/`. Copy câu hỏi mẫu bạn thích và phần Barem chấm ở mục `Phần 2: Barem chấm điểm`.
* **Ưu thế:** Bạn chỉ cần dán thẳng vào prompt. AI lập tức nắm được:
  - Ngữ cảnh câu hỏi (kịch bản thực tế).
  - Cấu trúc thang điểm (`[2 marks]`, `1 mark per bullet point to max 2`).
  - Các từ khóa kỹ thuật Cambridge bắt buộc phải có (`//` nghĩa là từ đồng nghĩa được chấp nhận).

### ⚡ TRƯỜNG HỢP 2: Bạn muốn tổng hợp đề ôn tập theo chuyên đề hoặc làm đề thi thử tự động
👉 **DÙNG FILE JSON (`.json`)**
* **Cách làm:** Sử dụng script Python đơn giản (có sẵn trong `scripts/`) để lọc nhanh các đề thi thuộc Paper mong muốn theo năm (ví dụ lấy toàn bộ Paper 1 của 3 năm gần nhất 2024–2026).
* **Ưu thế:** Dữ liệu có cấu trúc 100%, không bao giờ sót file, sẵn sàng nạp vào các pipeline tạo đề HTML tự động theo đúng tiêu chuẩn 3-Tier của môn 9618!
