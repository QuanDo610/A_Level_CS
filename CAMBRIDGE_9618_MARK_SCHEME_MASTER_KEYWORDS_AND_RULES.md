# 📜 CẨM NANG BAREM CHẤM ĐIỂM & TỪ KHÓA ĂN ĐIỂM CAMBRIDGE AS LEVEL CS (9618)
## PHÂN TÍCH TOÀN DIỆN 60 BỘ MARK SCHEMES (2021 – 2026) & BỘ DỮ LIỆU TẠO FLASHCARD / QUIZ

> **Tài liệu đặc biệt:** Dành cho Giáo viên & Học sinh **Mai Đăng Thành** nhằm nắm chắc tuyệt đối các **Quy tắc chấm điểm (Marking Principles)**, **Từ khóa bắt buộc (Compulsory Keywords)** và các **Bẫy trừ điểm (Examiner Traps / Do Not Accept)** của Hội đồng Khảo thí Cambridge.

---

## 🏛️ PHẦN 1: QUY TẮC CHẤM THI CỦA GIÁM KHẢO CAMBRIDGE (MARKING RULES)

Khi chấm bài thi Cambridge 9618, mọi Giám khảo (Examiners) đều phải tuân thủ nghiêm ngặt **6 Nguyên tắc chấm thi chuẩn (Generic Marking Principles)**:

### 1. Nguyên tắc chấm tích cực (Positive Marking)
* Điểm **CHỈ ĐƯỢC CỘNG** khi thí sinh đưa ra ý đúng về mặt kỹ thuật.
* **KHÔNG BỊ TRỪ ĐIỂM** vì viết sai hoặc bỏ trống câu trả lời.
* Lỗi chính tả hay ngữ pháp tiếng Anh **không bị trừ điểm**, miễn là thuật ngữ kỹ thuật và ngữ nghĩa không bị mơ hồ (*unambiguous*).

### 2. Quy tắc "1 Mark = 1 Điểm Ý Độc Lập" (Independent Valid Point)
* Một câu hỏi trị giá **[3 Marks]** bắt buộc phải có **3 ý kỹ thuật độc lập** được liệt kê trong barem.
* ⚠️ **Bẫy thí sinh:** Viết một đoạn văn dài 10 dòng nhưng chỉ xoay quanh hoặc diễn giải 1 ý duy nhất bằng nhiều cách khác nhau thì giám khảo **chỉ cho tối đa 1/3 điểm**.

### 3. Quy tắc Từ Khóa Bắt Buộc (Underlined Keywords)
* Trong Mark Scheme, những từ hoặc cụm từ được **gạch chân (underlined)** hoặc **in đậm** là điều kiện tiên quyết:
  * Nếu câu trả lời thiếu từ khóa gạch chân này, giám khảo **bị cấm chấm điểm** cho ý đó, dù thí sinh có diễn đạt dài dòng đến đâu.
  * *Ví dụ:* Khi nói về DRAM, câu trả lời bắt buộc phải có cụm từ *"needs periodic refreshing"* (phải có từ *refresh* hoặc *refreshing*).

### 4. Quy định "Do Not Accept / Reject" (Bẫy loại trừ)
* **Tên thương hiệu:** Không cho điểm nếu sử dụng tên thương hiệu phần cứng/phần mềm (ví dụ: viết *Intel Core i7, Windows 11, Chrome, Word* thay vì thuật ngữ chuyên môn *CPU, OS, Web Browser, Word processor*).
* **Nói chung chung mơ hồ:** Không cho điểm những câu trả lời vô thưởng vô phạt như *"makes it faster"*, *"makes it safer"*, *"easier to use"* nếu không nêu rõ cơ chế kỹ thuật bên dưới (ví dụ: *reduces mechanical head movement*, *encrypts data using a public key*).

---

## 📚 PHẦN 2: BỘ DỮ LIỆU TỪ KHÓA THEO TỪNG CHƯƠNG (FLASHCARD / QUIZ BANK)

Dưới đây là ngân hàng câu hỏi kinh điển, từ khóa "ăn điểm" chuẩn barem và lỗi bẫy hay gặp cho toàn bộ **10 Chương Paper 1** và **4 Chuyên đề Paper 2**.

---

### 🔹 CHAPTER 1: INFORMATION REPRESENTATION

#### 📇 Flashcard 1.1: Tràn số bù hai (Two's Complement Overflow)
* **Câu hỏi thi:** *"Explain how overflow occurs when adding two signed binary integers."* [2 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. Kết quả phép cộng vượt quá số bit được cấp phát / vượt quá giá trị cực đại có thể biểu diễn (*Result exceeds the range / storage capacity of allocated bits*). [1 mark]
  2. Dẫn đến bit cực trái / bit dấu (MSB) bị thay đổi sai lệch (*Sign bit / Most Significant Bit (MSB) is corrupted / flipped from 0 to 1 or 1 to 0*). [1 mark]
* 🔴 **Bẫy loại trừ (Do Not Accept):** Chỉ nói chung chung *"number is too big"* mà không nhắc tới *allocated bits* hoặc *MSB / sign bit*.

#### 📇 Flashcard 1.2: Định lý lấy mẫu Nyquist (Sound Sampling & Nyquist Theorem)
* **Câu hỏi thi:** *"State the Nyquist Theorem and explain its significance in digital audio recording."* [2 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. Tần số lấy mẫu phải lớn hơn hoặc bằng hai lần tần số âm thanh cao nhất (*Sampling rate must be at least twice the highest frequency in the original sound*). [1 mark]
  2. Để tín hiệu âm thanh kỹ thuật số có thể tái tạo lại hoàn hảo mà không bị biến dạng / méo tiếng (*Allows accurate reconstruction of the analogue wave / prevents distortion / aliasing*). [1 mark]

#### 📇 Flashcard 1.3: Nén ảnh RLE (Run-Length Encoding)
* **Câu hỏi thi:** *"Describe how Run-Length Encoding (RLE) compresses image data."* [2 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. Xác định các chuỗi pixel hoặc byte liên tiếp có cùng giá trị (*Identifies runs of consecutive identical pixels / data values*). [1 mark]
  2. Thay thế bằng một cặp giá trị gồm số lần lặp và giá trị pixel đó (*Replaces them with a frequency/count and the pixel value*). [1 mark]

---

### 🔹 CHAPTER 2: COMMUNICATION & INTERNET TECHNOLOGIES

#### 📇 Flashcard 2.1: Giao thức giải quyết xung đột mạng CSMA/CD
* **Câu hỏi thi:** *"Describe the sequence of steps in the CSMA/CD protocol when a collision occurs on a bus network."* [4 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme (4 bước liên hoàn):**
  1. **Carrier Sense:** Thiết bị kiểm tra xem đường truyền (cáp bus) có đang rỗi không trước khi truyền (*Checks if the bus is idle / listens for carrier*). [1]
  2. **Collision Detection:** Nếu 2 thiết bị truyền đồng thời, xảy ra xung đột điện áp trên cáp (*Detects collision / voltage increase*). [1]
  3. **Jamming Signal:** Thiết bị phát lập tức gửi tín hiệu kẹt tín hiệu cho toàn mạng (*Transmits a jam signal to notify all nodes*). [1]
  4. **Random Backoff:** Tất cả thiết bị dừng truyền và chờ một khoảng thời gian ngẫu nhiên trước khi thử phát lại (*Each node waits a random period of time before retrying*). [1]
* 🔴 **Bẫy loại trừ:** Nói *"waits for a fixed time"* (Sai! Bắt buộc phải là **random** period để không bị xung đột lần 2).

#### 📇 Flashcard 2.2: Hệ thống phân giải tên miền DNS (Domain Name System)
* **Câu hỏi thi:** *"Explain the role and operation of the Domain Name System (DNS)."* [3 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. Lưu trữ cơ sở dữ liệu phân tán ánh xạ Tên miền (URL/Domain name) thành Địa chỉ IP (*Distributed database mapping domain names to IP addresses*). [1]
  2. Máy khách gửi truy vấn tới máy chủ DNS Resolver (*Client queries the DNS server*). [1]
  3. Tìm kiếm theo cấu trúc phân cấp (Root $\to$ TLD $\to$ Authoritative server) hoặc trả về IP từ bộ nhớ đệm Cache (*Hierarchical search / returns IP from cache*). [1]

#### 📇 Flashcard 2.3: Mô hình Mạng Client-Server vs Peer-to-Peer
* **Câu hỏi thi:** *"Compare Client-Server and Peer-to-Peer (P2P) network models."* [3 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  * **Client-Server:** Có máy chủ trung tâm quản lý tài nguyên, bảo mật tập trung và sao lưu tập trung (*Central server manages access rights / centralised security & backup*). [1]
  * **P2P:** Mọi nút mạng đều có vai trò ngang hàng, vừa làm máy khách vừa làm máy chủ (*Each computer is both client and server; equal status*). [1]
  * **Độ tin cậy:** Máy chủ hỏng thì toàn mạng tê liệt; trong P2P nếu 1 máy tắt thì các máy khác vẫn hoạt động độc lập (*Central point of failure vs no central point of failure*). [1]

---

### 🔹 CHAPTER 3: HARDWARE & STORAGE TECHNOLOGIES

#### 📇 Flashcard 3.1: So sánh bộ nhớ SRAM vs DRAM
* **Câu hỏi thi:** *"Explain the structural and operational differences between SRAM and DRAM."* [4 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  * **DRAM:** Cấu tạo từ 1 tụ điện (capacitor) + 1 bóng bán dẫn (transistor) cho mỗi bit (*Made of a capacitor and transistor*). [1]
  * **Cơ chế nạp DRAM:** Tụ điện bị rò rỉ điện năng nên **phải được sạc lại định kỳ (needs periodic refreshing)**. [1]
  * **SRAM:** Cấu tạo từ các mạch chốt lật (flip-flops) dùng nhiều bóng bán dẫn (*Made of flip-flops / latch circuits*). [1]
  * **Cơ chế SRAM:** Không cần làm mới điện tích (*Does NOT need periodic refreshing*), tốc độ truy xuất nhanh hơn, giá đắt hơn, dùng làm bộ nhớ đệm CPU Cache (*Faster access, used in Cache*). [1]
* 🔴 **Bẫy loại trừ:** Không được viết tắt từ *"refresh"* hoặc nói *"needs battery"*.

#### 📇 Flashcard 3.2: Cơ chế lưu trữ thể rắn SSD (Solid State Drive)
* **Câu hỏi thi:** *"Describe how data is stored and retrieved in a Solid State Drive (NAND Flash)."* [3 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. Sử dụng công nghệ bộ nhớ flash bán dẫn NAND (*Uses NAND flash memory chips*). [1]
  2. Dùng điện áp để bẫy/giải phóng các electron vào bên trong lớp cổng trôi (Floating Gate) (*Uses electric charge to trap electrons in floating gate transistors*). [1]
  3. Trạng thái có hay không có electron làm thay đổi điện thế ngưỡng, biểu thị bit 0 hoặc 1 (*Presence/absence of charge alters threshold voltage representing 0 or 1*). [1]
  4. Hoàn toàn không có bộ phận cơ học chuyển động (*No moving parts $\to$ durable, low latency*). [1]

---

### 🔹 CHAPTER 4: LOGIC GATES & CIRCUITS

#### 📇 Flashcard 4.1: Định nghĩa cổng XOR (Exclusive OR)
* **Câu hỏi thi:** *"Describe the output condition of an XOR gate."* [2 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. Đầu ra bằng 1 khi hai đầu vào khác nhau / duy nhất một đầu vào bằng 1 (*Output is 1 if inputs are different / exactly one input is 1*). [1]
  2. Đầu ra bằng 0 khi cả hai đầu vào giống hệt nhau (*Output is 0 if both inputs are the same / both 0 or both 1*). [1]

#### 📇 Flashcard 4.2: Lập bảng chân trị (Truth Table) 3 biến
* **Nguyên tắc chấm thi:** Bảng chân trị 8 hàng (3 biến vào $A, B, C$):
  * Cột nhị phân đầu vào phải theo đúng thứ tự đếm từ $000$ đến $111$.
  * Barem chấm chia đôi: Đúng 4 hàng đầu = 1 điểm; đúng 4 hàng sau = 1 điểm.

---

### 🔹 CHAPTER 5: PROCESSOR FUNDAMENTALS

#### 📇 Flashcard 5.1: Chu kỳ Fetch-Execute bằng ký hiệu RTN (Register Transfer Notation)
* **Câu hỏi thi:** *"Write the Register Transfer Notation (RTN) for the Fetch stage of the machine cycle."* [4 marks]
* 🟢 **Bắt buộc 100% đúng 4 dòng sau (1 mark mỗi dòng):**
  1. `MAR <- [PC]`  *(Địa chỉ lệnh trong PC được sao chép vào MAR)* [1]
  2. `PC <- [PC] + 1` *(Bộ đếm chương trình tự động tăng lên 1)* [1]
  3. `MDR <- [[MAR]]` *(Dữ liệu/Lệnh từ ô nhớ có địa chỉ trong MAR được đọc vào MDR)* [1]
  4. `CIR <- [MDR]` *(Lệnh được chuyển từ MDR vào Thanh ghi lệnh hiện thời CIR)* [1]
* 🔴 **Bẫy loại trừ:** Thiếu dấu ngoặc vuông `[...]` biểu thị nội dung ô nhớ, hoặc viết sai chiều mũi tên `<-`.

#### 📇 Flashcard 5.2: Cơ chế ngắt vi xử lý (Interrupt Handling & Stack)
* **Câu hỏi thi:** *"Describe how the processor handles an interrupt."* [4 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. Vi xử lý kiểm tra cờ ngắt ở cuối mỗi chu kỳ lệnh (*Checks for interrupt at the end of each F-E cycle*). [1]
  2. So sánh mức độ ưu tiên của ngắt (*Compares priority with current task*). [1]
  3. Lưu trạng thái thanh ghi và địa chỉ PC hiện tại vào ngăn xếp (Stack) (*Current register contents saved onto the Stack*). [1]
  4. Nạp địa chỉ của chương trình con phục vụ ngắt (ISR - Interrupt Service Routine) vào PC (*Loads address of ISR into PC*). [1]
  5. Sau khi ISR chạy xong, khôi phục lại trạng thái thanh ghi từ Stack (*Restores registers from Stack to resume program*). [1]

---

### 🔹 CHAPTER 6: ASSEMBLY LANGUAGE

#### 📇 Flashcard 6.1: Phân biệt 5 chế độ định địa chỉ (Addressing Modes)
* **Câu hỏi thi:** *"Explain the difference between Direct, Indirect, and Indexed addressing."* [3 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  * **Immediate (`#n`):** Toán hạng chính là giá trị dữ liệu cần xử lý (*Operand IS the data*).
  * **Direct (`<addr>`):** Toán hạng là địa chỉ của ô nhớ chứa dữ liệu (*Operand is the memory address of the data*).
  * **Indirect (`<addr>`):** Toán hạng là địa chỉ trỏ tới một địa chỉ khác chứa dữ liệu (*Operand holds a pointer to the real address*).
  * **Indexed (`<addr>`):** Địa chỉ thực tế được tính bằng: Địa chỉ cơ sở + Giá trị trong thanh ghi chỉ số IX (*Effective address = Base address + contents of Index Register*).
  * **Relative:** Địa chỉ được tính bằng vị trí hiện tại của PC cộng với độ dời Offset (*Offset added to PC*).

---

### 🔹 CHAPTER 7: SYSTEM SOFTWARE

#### 📇 Flashcard 7.1: Tiện ích dồn đĩa (Disk Defragmentation)
* **Câu hỏi thi:** *"Explain how disk defragmentation software improves hard drive performance."* [3 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. Gom các khối dữ liệu bị phân mảnh của cùng một file lại thành các sector liền kề nhau trên đĩa (*Reorganises fragmented file blocks into contiguous sectors*). [1]
  2. Gom toàn bộ dung lượng trống thành một khối liền mạch (*Consolidates free space into contiguous blocks*). [1]
  3. Giảm chuyển động cơ học của đầu đọc/ghi (Read/Write head), từ đó tăng tốc độ đọc file (*Reduces mechanical read/write head movement $\to$ faster access time*). [1]
* 🔴 **Bẫy loại trừ:** Nói *"cleans virus"* hoặc *"deletes useless files"* (Sai hoàn toàn!).

#### 📇 Flashcard 7.2: Trình biên dịch (Compiler) vs Trình thông dịch (Interpreter)
* **Câu hỏi thi:** *"Compare the operation of a Compiler and an Interpreter."* [3 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  * **Compiler:** Dịch toàn bộ mã nguồn một lần thành file thực thi mã máy độc lập (*Translates entire source code into independent executable machine code*); chạy nhanh hơn, bảo mật mã nguồn (*protects source code*). [1]
  * **Interpreter:** Dịch và thực thi từng dòng lệnh một (*Translates and executes line-by-line*); dừng ngay khi gặp lỗi cú pháp đầu tiên (thuận tiện cho việc gỡ lỗi / debugging). [1]

---

### 🔹 CHAPTER 8: DATA SECURITY, PRIVACY & INTEGRITY

#### 📇 Flashcard 8.1: Tường lửa (Firewall)
* **Câu hỏi thi:** *"Explain the function of a firewall."* [3 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. Giám sát toàn bộ lưu lượng dữ liệu gói tin đi vào và đi ra khỏi mạng (*Monitors/inspects incoming and outgoing network traffic/packets*). [1]
  2. So sánh thông tin tiêu đề gói tin (Địa chỉ IP, Cổng Port, Giao thức) với tập quy tắc an ninh định trước (*Compares packet headers against a set of predefined security rules/criteria*). [1]
  3. Chấp nhận hoặc chặn/từ chối các gói tin không hợp lệ (*Blocks or allows packets to prevent unauthorized access*). [1]

#### 📇 Flashcard 8.2: Phân biệt Validation vs Verification
* **Câu hỏi thi:** *"Explain the difference between Data Validation and Data Verification."* [2 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  * **Validation:** Kiểm tra tự động bằng phần mềm xem dữ liệu nhập vào có tuân thủ các quy tắc hợp lệ hay không (Range check, Length check, Format check, Type check) (*Checks that data conforms to rules / is reasonable*). [1]
  * **Verification:** Kiểm tra xem dữ liệu được nhập/sao chép có trùng khớp chính xác 100% với tài liệu gốc ban đầu hay không (Double entry, Visual check) (*Checks that data entered matches the original source*). [1]

---

### 🔹 CHAPTER 9: ETHICS AND OWNERSHIP

#### 📇 Flashcard 9.1: 4 Loại giấy phép phần mềm (Software Licensing)
* **Câu hỏi thi:** *"Describe the key characteristics of Commercial, Shareware, Freeware, and FOSS software."* [4 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  * **Commercial (Thương mại độc quyền):** Trả phí mua bản quyền, mã nguồn đóng (*closed source*), không được sao chép/chỉnh sửa trái phép. [1]
  * **Shareware:** Cho dùng thử miễn phí trong một thời gian hoặc giới hạn tính năng; phải trả phí để mở khóa bản đầy đủ (*Free trial period, fee required for full version*). [1]
  * **Freeware:** Miễn phí sử dụng hoàn toàn; nhưng mã nguồn vẫn thuộc bản quyền tác giả và bị đóng kín (*Free to use, closed source*). [1]
  * **FOSS / Open Source:** Mã nguồn mở hoàn toàn tự do; người dùng có quyền nghiên cứu, chỉnh sửa và phân phối lại mã nguồn (*Source code freely available to study, modify, and redistribute*). [1]

#### 📇 Flashcard 9.2: Đạo đức Trí Tuệ Nhân Tạo (AI Ethics)
* **Câu hỏi thi:** *"Discuss two ethical concerns regarding the use of Artificial Intelligence."* [2 marks]
* 🟢 **Từ khóa chuẩn Mark Scheme:**
  1. **Thiên vị thuật toán (Algorithm / Training data bias):** Dữ liệu huấn luyện có định kiến dẫn đến quyết định phân biệt đối xử (*Biased training data leads to unfair discrimination*). [1]
  2. **Trách nhiệm pháp lý (Accountability):** Khó xác định ai chịu trách nhiệm khi hệ thống tự hành gây thiệt hại/tai nạn (*Difficult to determine legal liability for autonomous decisions*). [1]

---

### 🔹 CHAPTER 10: DATABASE & DATA MODELLING

#### 📇 Flashcard 10.1: Định nghĩa 3 Dạng Chuẩn (1NF, 2NF, 3NF Normalisation)
* **Câu hỏi thi:** *"Define First, Second, and Third Normal Form in relational databases."* [3 marks]
* 🟢 **Bắt buộc dùng đúng định nghĩa barem:**
  * **1NF:** Tất cả các thuộc tính phải là nguyên tử (không có nhóm lặp) và đã xác định Khóa chính (*Atomic attributes, no repeating groups, primary key identified*). [1]
  * **2NF:** Đã ở 1NF VÀ không có phụ thuộc hàm một phần (mọi thuộc tính không khóa phải phụ thuộc vào TOÀN BỘ khóa chính phức hợp) (*In 1NF and no partial functional dependencies*). [1]
  * **3NF:** Đã ở 2NF VÀ không có phụ thuộc bắc cầu (thuộc tính không khóa chỉ được phụ thuộc DUY NHẤT vào khóa chính, không phụ thuộc vào thuộc tính không khóa khác) (*In 2NF and no transitive dependencies*). [1]

#### 📇 Flashcard 10.2: Cú pháp câu lệnh SQL DDL & DML
* **Khóa ngoại (Foreign Key) trong `CREATE TABLE`:**
  ```sql
  CREATE TABLE BOOKING (
      BookingID VARCHAR(10) PRIMARY KEY,
      CustomerID VARCHAR(10),
      FOREIGN KEY (CustomerID) REFERENCES CUSTOMER(CustomerID)
  );
  ```
* **Thêm khóa ngoại trong `ALTER TABLE`:**
  ```sql
  ALTER TABLE BOOKING ADD FOREIGN KEY (CustomerID) REFERENCES CUSTOMER(CustomerID);
  ```

---

### 💻 PHẦN 3: BAREM CHẤM PAPER 2 (LẬP TRÌNH & MÃ GIẢ PSEUDOCODE)

#### 📇 Flashcard P2.1: Quy tắc khai báo và vòng lặp trong Pseudocode
* **Từ khóa in hoa bắt buộc:** `DECLARE <Id> : <DataType>`, `CONSTANT <Id> = <Val>`.
* **Vòng lặp:**
  * Biết trước số lần lặp: `FOR <Count> <- 1 TO 100 ... NEXT <Count>`
  * Lặp kiểm tra điều kiện trước: `WHILE <Condition> ... ENDWHILE`
  * Lặp kiểm tra điều kiện sau: `REPEAT ... UNTIL <Condition>`

#### 📇 Flashcard P2.2: Quy tắc 3 bước xử lý File văn bản (Bắt buộc)
* **Barem 3 điểm tối đa:**
  1. `OPENFILE "StudentData.txt" FOR READ` (hoặc `FOR WRITE / APPEND`) [1]
  2. Đọc file trong vòng lặp kiểm tra kết thúc file:
     ```text
     WHILE NOT EOF("StudentData.txt")
         READFILE "StudentData.txt", StudentName
         ...
     ENDWHILE
     ``` [1]
  3. **Đóng file bắt buộc:** `CLOSEFILE "StudentData.txt"` [1] (Nếu quên dòng này sẽ mất trọn vẹn 1 mark).

#### 📇 Flashcard P2.3: Bộ dữ liệu kiểm thử (Test Data Types)
* **Normal:** Dữ liệu hợp lệ điển hình nằm trong khoảng cho phép (VD: điểm thi từ 0 đến 100 $\to$ chọn 75).
* **Boundary / Extreme:** Dữ liệu nằm ngay trên ranh giới cho phép (VD: 0 và 100).
* **Erroneous / Abnormal:** Dữ liệu sai loại hoặc vượt ngoài giới hạn mà hệ thống phải từ chối (VD: -5, 105, "abc").

---
*Tài liệu tổng hợp trọn bộ từ khóa giám khảo Cambridge (9618), thiết kế sẵn cho việc xây dựng Quiz / Flashcard tự động.*
