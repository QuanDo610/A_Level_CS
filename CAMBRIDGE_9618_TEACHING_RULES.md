# 📜 CAMBRIDGE INTERNATIONAL AS & A LEVEL COMPUTER SCIENCE (9618)
## MASTER TEACHING RULES & SYSTEM GENERATION PROTOCOL

> **Language Protocol:**
> All generated study guides, revision materials, mock exams, interactive tools, and mark schemes MUST be **100% in Academic English** (matching Cambridge International Examinations standards). Bilingual notes may only be included as brief annotations if explicitly requested.

---

## ⚡ MANDATORY RULE: THE 3-TIER GENERATION SUITE FOR EVERY REQUEST
Whenever the user requests content/materials for ANY Chapter (or pair of Chapters), Antigravity **MUST AUTOMATICALLY GENERATE ALL THREE (3) COMPONENT FILES**:

1. 📘 **Tier 1: Coursebook Chapter Review (`chapter_reviews/`):**
   * Path: `chapter_reviews/ChapterX_Review_<Topic>.html`
   * Purpose: Deep-dive concept explanations based directly on the Coursebook.
   * Required Elements: Learning Objectives Checklist, Step-by-Step Worked Examples, KaTeX Math Formulas, Interactive Mini Knowledge-Checks with toggleable answers, and Chapter Vocabulary Glossary.

2. 📖 **Tier 2: Master Revision & Key Answer Guide (`revisions/`):**
   * Path: `revisions/Master_Revision_ChapterX_Y.html`
   * Purpose: High-alert exam synthesis focusing on Cambridge Mark Scheme key points.
   * Required Elements: Bold and <span style="color:#dc2626; font-weight:bold;">Red Alert Keywords / Traps</span>, <span style="color:#059669; font-weight:bold;">Green Mark Scheme Award Points</span>, Examiner Marking Case Studies (0% vs 50% vs 100% partial credit breakdowns), and Core Keyword Quick-Check Matrix.

3. 📋 **Tier 3: 3-Year Master Past Paper Exam (`exam/`):**
   * Path: `exam/Master_Exam_2024_2026_ChapterX_Y.html`
   * Purpose: Authentic exam assessment.
   * Required Elements: 100% authentic questions collected from the official 2024–2026 Past Papers (with exact citations e.g. `[9618/11/M/J/26]`), automated scoring engine, KaTeX rendering, instant Cambridge Mark Scheme reveal, interactive drawing boards/inputs, and a single-click `📥 Download Submission File (.txt)` button.

---

## 📐 MANDATORY PROTOCOL: HTML MATH & SYMBOL RENDERING
1. **Never Output Raw LaTeX Tokens in HTML Text:**
   * **STRICT PROHIBITION:** Never write raw LaTeX strings like `$\to$`, `$\ge$`, `$\le$`, `$\times$`, or `$\approx$` directly in HTML text without rendering libraries.
2. **Dual-Rendering Implementation:**
   * **For Mathematical Formulas:**
     ALWAYS include KaTeX CDN in the `<head>` of any HTML file:
     ```html
     <!-- KaTeX LaTeX Formula Rendering Library -->
     <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
     <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
     <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js" onload="renderAllMath()"></script>
     ```
     And call `renderAllMath()` at the bottom of the script:
     ```javascript
     function renderAllMath() {
       if (window.renderMathInElement) {
         renderMathInElement(document.body, {
           delimiters: [
             {left: '$$', right: '$$', display: true},
             {left: '\\[', right: '\\]', display: true},
             {left: '\\(', right: '\\)', display: false},
             {left: '$', right: '$', display: false}
           ],
           throwOnError: false
         });
       }
     }
     ```
   * **For Inline Symbols & Prose:**
     Use native Unicode characters directly in HTML prose for instant offline rendering:
     - Arrows: `→`, `←`, `↔`
     - Inequalities: `≥`, `≤`, `≠`
     - Math: `×`, `÷`, `±`, `≈`, `∞`

---

## 💻 MANDATORY PROTOCOL: CAMBRIDGE 9618 PSEUDOCODE FORMATTING & CODE DISPLAY

### 1. Strict HTML & CSS Requirements for Pseudocode Blocks:
* **Preserve Whitespace & Indentation:** Every `.code-box` or code block MUST have `white-space: pre-wrap; font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; tab-size: 4;`. Never use a generic `<div>` without `white-space: pre-wrap;` because leading spaces and indentation will collapse in the browser.
* **Standard Styling:**
  ```css
  .code-box {
    background: #090d16;
    color: #f8fafc;
    padding: 14px 18px;
    border-radius: 8px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 13.5px;
    line-height: 1.55;
    margin: 10px 0;
    overflow-x: auto;
    border: 1px solid #1e293b;
    white-space: pre-wrap; /* MANDATORY: Preserves indentation and line breaks */
    tab-size: 4;
  }
  ```

### 2. Cambridge 9618 Official Pseudocode Syntax Standards:
* **All Keywords MUST be UPPERCASE:**
  - Control Flow: `IF ... THEN ... ELSE ... ENDIF`, `CASE OF ... OTHERWISE ... ENDCASE`
  - Loops: `FOR ... <- ... TO ... [STEP ...] ... NEXT ...`, `WHILE ... DO ... ENDWHILE`, `REPEAT ... UNTIL ...`
  - Subroutines: `FUNCTION ... RETURNS ...` / `ENDFUNCTION` / `RETURN`, `PROCEDURE ...` / `ENDPROCEDURE` / `CALL`, `BYVAL`, `BYREF`
  - Declarations: `DECLARE`, `CONSTANT`, `TYPE ... ENDTYPE`, `ARRAY`, `OF`
  - File I/O: `OPENFILE ... FOR READ/WRITE/APPEND`, `READFILE`, `WRITEFILE`, `CLOSEFILE`, `EOF()`
  - Terminal I/O: `INPUT`, `OUTPUT`
  - Operators: `AND`, `OR`, `NOT`, `MOD`, `DIV`
* **Assignment vs Comparison:**
  - Assignment is ALWAYS `<-` (or `←`), NEVER single `=` for variable assignment.
  - Comparison uses `=`, `<>`, `<`, `>`, `<=`, `>=`.
* **Data Types in UPPERCASE:** `INTEGER`, `REAL`, `CHAR`, `STRING`, `BOOLEAN`, `DATE`.
* **String & Array Indexing:** Strictly 1-indexed in Cambridge pseudocode (`ARRAY[1:10]`, `MID(Str, 1, 1)`).
* **Indentation Standard:** Exactly 3 or 4 spaces per nesting level (nested loops, branches, subroutines).

### 3. Full Reference Pseudocode in Mark Schemes:
* Whenever an exam question asks for pseudocode (subroutines, algorithms, loops, validations), the **Mark Scheme MUST provide**:
  1. The point-by-point marking rubric (e.g. `1 mark for function header... [1m]`).
  2. **THE COMPLETE, FULLY INDENTED REFERENCE PSEUDOCODE SOLUTION** inside a styled `<pre class="code-box"><code>` block.
  3. Never leave solutions as plain text summaries; students and teachers must see the exact, syntactically perfect Cambridge pseudocode implementation.

---

## 🏛️ PART 1: THE CAMBRIDGE MARKING PRINCIPLES & POSITIVE POINT SCORING

Cambridge examiners award marks based on **positive marking** (points earned for valid, precise technical statements, not deducted for spelling errors unless meaning is compromised).

### 1. The "1 Mark = 1 Independent Valid Point" Rule
* A question with **[3 Marks]** requires **3 distinct mark points** from the official mark scheme.
* Writing a long narrative that repeats 1 core concept in 3 different ways will only receive **1/3 marks**.

---

## 🔑 PART 2: SPECIFIC MARKING RULES BY SYLLABUS TOPIC

### 🔹 Chapter 1 & 2 (Representation & Communication)
* **Two's Complement Overflow:** Result *exceeds allocated bit storage [1]* and *corrupts the Most Significant Bit (sign bit) [1]*.
* **CSMA/CD on Bus:** *Carrier Sense [1]*, *Jamming signal on collision [1]*, and *Random backoff wait [1]*.

### 🔹 Chapter 3 & 4 (Hardware & Logic Gates)
* **SRAM vs DRAM:** DRAM uses *capacitor + transistor [1]* (needs *periodic charge refreshing [1]*); SRAM uses *flip-flops [1]* (*no refreshing [1]*).
* **XOR Operation Phrasing:** Output 1 *if inputs are different / exactly one input is 1 [1]*, output 0 *if both inputs are identical [1]*.

### 🔹 Chapter 5 & 6 (Processor Fundamentals & Assembly)
* **Register Transfer Notation (RTN):** `MAR <- [PC]`, `PC <- [PC] + 1`, `MDR <- [[MAR]]`, `CIR <- [MDR]`.
* **Addressing Modes:** Immediate (actual value), Direct (memory address), Indirect (address holds pointer to real address), Indexed (base address + Index Register IX).

### 🔹 Chapter 7 & 8 (System Software & Security)
* **Multi-tasking Support:** Memory management allocates *isolated partitions/paging [1]* (prevents overwriting [1]); Process management allocates *CPU time slices (quanta) [1]*.
* **Disk Defragmentation:** Rearranges fragmented blocks into *contiguous sectors [1]*, *reduces mechanical read/write head movement [1]*, speeding up access time [1].
* **Firewalls:** *Inspects incoming and outgoing packets [1]*, compares against *security rules [1]*, *blocks unauthorized traffic [1]*.

### 🔹 Chapter 9 (Ethics, Ownership & AI)
* **Software Licensing:**
  - *Commercial / Proprietary:* Paid license, closed source [1], no unauthorized copying, modifying, or redistributing [1].
  - *Free and Open Source (FOSS):* Source code freely accessible [1], freedom to study, modify, and redistribute [1].
  - *Shareware:* Free trial period / limited features [1], fee required for full version [1].
  - *Freeware:* Free to use [1], source code remains closed/copyrighted [1].
* **Copyright Reasons:** Legal ownership protection [1], prevents commercial piracy/theft [1], safeguards financial revenue [1].
* **AI Ethics:** Training data bias [1], accountability for autonomous decisions [1], job displacement [1].

### 🔹 Chapter 10 (Database & Data Modelling)
* **Relational Database Advantages vs Flat Files:** Eliminates *data redundancy/duplication [1]*, prevents *data inconsistency [1]*, enforces *referential integrity [1]*, provides *complex SQL querying [1]*.
* **Normalisation Definitions:**
  - *1NF:* All attributes are atomic (no repeating groups) [1], primary key identified [1].
  - *2NF:* In 1NF [1], and NO partial functional dependencies (all non-key attributes fully functionally dependent on the entire primary key) [1].
  - *3NF:* In 2NF [1], and NO transitive dependencies (non-key attributes depend ONLY on the primary key, not on another non-key attribute) [1].
* **SQL Syntax Rules:**
  - Table creation: `CREATE TABLE <Table> (Col1 DataType PRIMARY KEY, Col2 DataType, FOREIGN KEY (Col2) REFERENCES <Parent>(Col2))`
  - Alter table: `ALTER TABLE <Table> ADD FOREIGN KEY (<Col>) REFERENCES <Parent>(<Col>)`
  - Query: `SELECT ... FROM ... WHERE ... GROUP BY ... ORDER BY ...`

### 🔹 Chapter 12 (Algorithm Design & Modular Subroutines - Paper 2)
* **Computational Thinking:**
  - *Abstraction:* Filtering out unnecessary/irrelevant details [1] and focusing only on essential characteristics to reduce problem complexity [1].
  - *Decomposition:* Breaking down a complex problem into smaller, manageable, self-contained sub-problems [1].
* **Structure Chart Conventions:**
  - *Data Parameter:* Arrow with an open circle ($\circ \rightarrow$) passing variable data [1].
  - *Control Flag:* Arrow with a solid/filled circle ($\bullet \rightarrow$) passing boolean/status signals [1].
  - *Selection:* Diamond shape at lower border of module box [1].
  - *Iteration:* Curved circular loop arrow around subroutine connections [1].
* **Stepwise Refinement:** Successively decomposing high-level tasks into finer, more detailed steps [1] until instructions are clear enough to directly translate into code [1].
* **Flowchart ISO Shapes:** Oval (Terminator) [1], Parallelogram (Input/Output) [1], Rectangle (Process) [1], Diamond (Decision) [1], Double-line Rectangle (Predefined Sub-routine) [1].
* **Procedures vs Functions & Parameters:**
  - *Function:* Returns a single value [1] in an expression; requires `RETURNS <type>` and `RETURN <val>` [1].
  - *Procedure:* No direct return value [1], called via standalone `CALL <name>(...)` [1].
  - *BYVAL:* Local copy created [1], caller's variable remains unchanged [1].
  - *BYREF:* Passes memory address [1], caller's variable is directly modified [1].

### 🔹 Chapter 13 (Data Types and Structures - Paper 2)
* **Record Types (`TYPE ... ENDTYPE`):** Composite heterogeneous structure grouping different data types [1]. Fields accessed via dot notation `Record.Field` [1].
* **Arrays vs Records:** Arrays store homogeneous elements of the same type by numerical index [1]; Records store heterogeneous fields of differing types by field identifier [1].
* **File Handling Protocol:** `OPENFILE <f> FOR READ/WRITE/APPEND` [1], check `WHILE NOT EOF(<f>)` [1], `READFILE` / `WRITEFILE` [1], mandatory `CLOSEFILE <f>` [1].
* **ADTs:** Stack = LIFO with `TopOfStackPointer` (Push/Pop) [1]; Queue = FIFO with `HeadPointer`/`TailPointer` (Enqueue/Dequeue) [1].

### 🔹 Chapter 14 (Programming & String Manipulation - Paper 2)
* **String Indexing:** Strictly 1-indexed in Cambridge 9618 pseudocode [1]. `MID(Str, Start, Len)` starts at 1 [1].
* **Division Operators:** `DIV` returns whole integer quotient (discards remainder) [1]; `MOD` returns integer remainder [1].
* **String Functions:** `LENGTH(Str)` returns integer count [1]; `ASC(Char)` returns ASCII integer [1]; `CHR(Code)` returns character [1].

### 🔹 Chapter 15 (Software Development & Testing - Paper 2)
* **Error Types:**
  - *Syntax Error:* Violates grammatical rules of programming language [1]; caught before execution during translation [1].
  - *Runtime Error:* Illegal operation attempted during execution (division by zero, null pointer, array out of bounds) [1]; causes program to halt/crash [1].
  - *Logic Error:* Program executes to completion without crashing but generates incorrect output due to flawed algorithm [1].
* **Testing Methods:**
  - *White-Box Testing:* Tests internal source code structure and exercises all execution pathways [1].
  - *Black-Box Testing:* Tests program functionality against specification without knowledge of internal code [1].
  - *Stub Testing:* Uses dummy subroutines returning predetermined values to test top-level module control [1].
* **Test Data Types:** Normal (valid typical values) [1], Boundary/Extreme (values at exact outer limits) [1], Abnormal/Erroneous (invalid values/types rejected with error) [1].
* **Software Maintenance:** Corrective (fixing bugs in operational use) [1], Adaptive (adapting to environmental changes) [1], Perfective (enhancing performance or adding user features) [1].

---

## 🎯 PART 3: GRADE BOUNDARIES & TARGETS (AS LEVEL 9618)

* **Paper 1 (Theory Fundamentals):** 75 Marks | 1 hour 30 mins
* **Paper 2 (Problem-Solving & Programming):** 75 Marks | 2 hours

$$\text{Grade A: } \ge 99/150 \; (66\%) \quad|\quad \text{Grade B: } \ge 85/150 \; (57\%) \quad|\quad \mathbf{\text{Grade C (Primary Target): }} \ge 77/150 \; (51\%)$$

---

## 🏛️ PART 4: MANDATORY PROTOCOL FOR EXAM GRADING & HTML EVALUATION REPORTS

Whenever the user requests grading of any test/homework for student **Mai Đăng Thành**, Antigravity **MUST STRICTLY COMPLY WITH THE FOLLOWING PROTOCOL**:

### 1. ⏰ Teaching & Examination Routine
* **In Class (Trong tiết học):** Administer **Paper 2 (Problem-Solving & Programming Skills - 75 Marks)** under official exam timer of **2 hours 00 mins (120 mins)**.
* **Homework (Trước khi ra về):** Assign 1 **Paper 1 (Theory Fundamentals - 75 Marks)** as homework under official exam timer of **1 hour 30 mins (90 mins)**.
* **File Organization:**
  - All past chapter test submissions (`Cambridge_9618_Master_Exam_Ch*.txt`) are archived in subfolder: `MaiDangThanh/chapter_exams/`.
  - All exam and homework student submissions (`*.txt`) reside directly in `MaiDangThanh/`.
  - All graded reports (`*.html` and `*.txt`) and review summaries reside organized in subfolder: `MaiDangThanh/reports/`.

### 2. 🎨 3-Tier Mandatory Color-Coding Rules for Graded Questions
Every question card (`.q-row`) in the HTML report and its corresponding bar in the score chart MUST adhere to this exact 3-color tier:
* 🟢 **MÀU XANH LÁ (Green - `#059669` / `#dcfce7` / `#86efac`):**
  - **Condition:** Questions awarded **100% full marks (Tuyệt đối)**.
  - **Badge & Note Example:** `🟢 Đạt tuyệt đối 8/8 điểm! Kỹ năng đọc mã Assembly và hiểu chế độ định địa chỉ của Thành rất vững.`
* 🟡 **MÀU VÀNG (Amber/Yellow - `#d97706` / `#fef3c7` / `#fde68a`):**
  - **Condition:** Questions that **did not achieve full marks** but scored **at least 50% ($\ge 50\%$ to $< 100\%$)**.
  - **Badge & Note Example:** `🟡 Chưa ăn được điểm tuyệt đối (9/10 điểm)...`
* 🔴 **MÀU ĐỎ (Red - `#dc2626` / `#fee2e2` / `#fca5a5`):**
  - **Condition:** Questions scoring **less than half marks ($< 50\%$)** (e.g. unattempted / `[No Answer]`).
  - **Badge & Note Example:** `🔴 Chưa được phân nửa số điểm (0/11 điểm)...`

### 3. ⚖️ Side-by-Side Comparison Layout for ALL Questions
Every single question and sub-question MUST be formatted in a two-column `.answer-grid`:
* **Left Column:** `BÀI LÀM CỦA THÀNH (CANDIDATE RESPONSE):` containing the candidate's exact raw submission (including `[No Answer]` if skipped).
* **Right Column:** `OFFICIAL CAMBRIDGE MARK SCHEME (100% ENGLISH):` containing the **100% Academic English** official Cambridge mark scheme with point badges `[1]`, `[2]`. **STRICT PROHIBITION:** Never translate or mix Vietnamese into the Cambridge Mark Scheme box.
* **Bottom Note:** `.examiner-note` containing pedagogical commentary in Vietnamese to explain specifically why marks were earned or lost to the student and parents.

### 4. 📊 Data Visualizations & Parent Communication
* **Chart.js Visuals:**
  - Interactive **Bar Chart** comparing Candidate Marks vs Maximum Marks, color-coded per question matching the 3-tier rules (Green, Yellow, Red).
  - Interactive **Radar Chart** assessing syllabus topic mastery (0% to 100%).
* **Thư gửi Quý Phụ Huynh & Học Sinh:** High-empathy, objective pedagogical summary highlighting core strengths (efficiency on attempted questions, tiệm cận Grade A*), explaining time management causes for forfeited marks, and providing a concrete 3-step action plan.
* **One-Click Print to PDF Button:** Always include `window.print()` button on top right for instant export to send to parents.
* **Single Organized Storage Location:** Save all reports directly into `MaiDangThanh/reports/Cambridge_9618_<Name>_Graded_Report.html` (do NOT create duplicate copies in the root folder to keep the workspace tidy).
