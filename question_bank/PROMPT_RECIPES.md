# 🧪 PROMPT RECIPES: CẨM NANG PROMPT TẠO ĐỀ & TỔNG HỢP ÔN TẬP
> Tuyển tập các mẫu câu lệnh (Prompt Templates) tối ưu hóa riêng cho **Cambridge International AS & A Level Computer Science (9618)** sử dụng dữ liệu từ Ngân hàng Đề thi `question_bank/`.

---

## 📋 MẪU 1: Tạo Câu Hỏi Mới Tương Đương Độ Khó Từ Đề Gốc (Question Cloning)
*Mục đích: Lấy 1 câu từ file Markdown trong `question_bank/markdown/`, biến đổi kịch bản mới nhưng giữ 100% chuẩn phong cách khảo thí Cambridge và barem điểm.*

```markdown
Bạn là chuyên gia khảo thí quốc tế của Cambridge International Examinations môn Computer Science (9618).
Dưới đây là một câu hỏi thực tế trích từ đề thi chính thức kèm Mark Scheme chuẩn:

=== CÂU HỎI GỐC (Trích từ Question Paper) ===
[Dán phần câu hỏi từ Part 1 của file .md vào đây]

=== BAREM CHẤM GỐC (Trích từ Mark Scheme) ===
[Dán phần đáp án từ Part 2 của file .md vào đây]

YÊU CẦU:
1. Tạo 1 CÂU HỎI MỚI HOÀN TOÀN dựa trên cùng chủ đề/tiêu chuẩn kiến thức trên.
2. Đổi ngữ cảnh/kịch bản (ví dụ: thay vì Anya quét ảnh thì đổi thành kỹ sư vệ tinh truyền dữ liệu, hoặc thư viện trường học quản lý sách).
3. Giữ nguyên tổng số điểm, cấu trúc các câu hỏi con (part a, b, c) và các từ khóa hành động (Describe, Explain, State, Compare, Complete the trace table...).
4. Soạn thảo BAREM CHẤM ĐIỂM (Mark Scheme) chi tiết chuẩn Cambridge:
   - Ghi rõ điều kiện phân bổ điểm (ví dụ: "1 mark per bullet point to max 3").
   - Cung cấp từ khóa bắt buộc và các từ đồng nghĩa được chấp nhận ngăn cách bằng "//".
   - Liệt kê lỗi sai phổ biến học sinh hay mắc (Examiner's Alert / Misconception).
```

---

## 🧠 MẪU 2: Tổng Hợp Chuyên Đề Ôn Tập Trọng Tâm (Topic Master Synthesis)
*Mục đích: Yêu cầu AI quét một loạt câu hỏi hoặc tổng hợp kiến thức từ các năm gần nhất để làm cẩm nang ôn tập thi.*

```markdown
Bạn là Trưởng bộ môn Tin học Cambridge 9618. Hãy tổng hợp một tài liệu ôn tập cấp tốc (Master Revision Guide) cho chuyên đề: [CHỌN 1 CHỦ ĐỀ: ví dụ Chapter 6 Assembly Language / Chapter 13 Data Structures / Chapter 4 Logic Gates].

Dựa trên xu hướng ra đề của Cambridge từ năm 2021 đến 2026:
1. TỔNG HỢP CÁC DẠNG CÂU HỎI HAY GẶP:
   - Liệt kê 3 dạng câu hỏi xuất hiện với tần suất cao nhất trong các kỳ thi May/June và Oct/Nov.
   - Mỗi dạng nêu 1 ví dụ câu hỏi tiêu biểu kèm phân tích barem điểm.
2. DANH MỤC TỪ KHÓA BẮT BUỘC (MARK SCHEME KEYWORDS):
   - Những từ khóa bắt buộc phải viết vào bài thi để lấy trọn điểm (Full Marks).
   - Những cách diễn đạt học sinh thường dùng nhưng bị trừ điểm hoặc không được chấp nhận.
3. BÀI TẬP RÈN LUYỆN:
   - 2 câu hỏi mức độ trung bình (3–4 marks).
   - 1 câu hỏi mức độ vận dụng cao (6–8 marks) kèm đáp án chi tiết.
```

---

## 💻 MẪU 3: Tạo Bài Thi Thực Hành Pseudocode & Trace Table (Paper 2)
*Mục đích: Sinh đề bài giải thuật và bảng truy vết biến chuẩn cú pháp Cambridge Pseudocode.*

```markdown
Bạn là Giám khảo chấm thi Paper 2 (Fundamental Problem-Solving & Programming Skills) môn Cambridge CS 9618.
Hãy tạo một bài tập Thuật toán & Bảng truy vết (Trace Table) hoàn chỉnh:

QUY TẮC CÚ PHÁP BẮT BUỘC (Strict Cambridge Pseudocode Standards):
- Toàn bộ từ khóa viết HOA: FUNCTION, ENDFUNCTION, PROCEDURE, ENDPROCEDURE, FOR...TO...NEXT, WHILE...ENDWHILE, REPEAT...UNTIL, IF...THEN...ELSE...ENDIF.
- Phép gán bắt buộc dùng "<-" (không dùng dấu "=").
- Kiểu dữ liệu viết HOA: INTEGER, REAL, STRING, CHAR, BOOLEAN.
- Chỉ số mảng bắt đầu từ 1 (1-indexed).

NỘI DUNG YÊU CẦU:
1. Đề bài mô tả bài toán thực tế (ví dụ: thuật toán lọc số nguyên tố, đảo chuỗi, hoặc tìm kiếm nhị phân).
2. Đoạn mã Pseudocode chuẩn xác (8-15 dòng) chứa vòng lặp và câu lệnh điều kiện.
3. Kẻ bảng Trace Table với đầy đủ các cột: biến đếm, điều kiện kiểm tra, giá trị mảng, và OUTPUT.
4. Barem điểm chấm (Mark Scheme) cho từng dòng trong Trace Table (tổng 6 đến 8 điểm).
```

---

## ⚡ MẪU 4: Tạo File Đề Thi Tương Tác HTML (Tier 3 Master Exam)
*Mục đích: Dùng kèm với bộ quy tắc trong `CAMBRIDGE_9618_TEACHING_RULES.md` để sinh ra đề thi HTML tự chấm điểm.*

```markdown
Dựa trên các câu hỏi chính thức trong ngân hàng đề `question_bank/`, hãy tạo một file đề thi thử HTML độc lập (Stand-alone Interactive Master Exam) theo đúng chuẩn CAMBRIDGE_9618_TEACHING_RULES.md:
- Thư mục lưu: `exam/Paper1_Master_Exam_Chapters[X]_[Y].html`
- Gồm các câu hỏi trích dẫn mã đề chính xác (ví dụ: [9618/11/M/J/25]).
- Tích hợp KaTeX để hiển thị công thức toán.
- Giao diện Dark theme chuyên nghiệp, có ô gõ bài làm, nút xem barem điểm Cambridge, và nút tải bài làm về máy dạng file .txt.
```
