# QUY TẮC HIỂN THỊ CÔNG THỨC TOÁN TRÊN FILE HTML (BẮT BUỘC)

> **LƯU Ý QUAN TRỌNG:** Mọi file HTML trong thư mục này có chứa công thức toán học (LaTeX / Math: `\( ... \)`, `$$ ... $$`) **bắt buộc phải nhúng thư viện KaTeX CDN** (hoặc MathJax) để công thức được render chuẩn xác, không bị lỗi hiển thị text thô cho học sinh.

---

## 1. Đoạn mã mẫu chuẩn chèn vào thẻ `<head>` của file HTML

```html
<!-- KaTeX CSS & JS for Math Rendering -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {
    delimiters: [
      {left: '$$', right: '$$', display: true},
      {left: '\\(', right: '\\)', display: false}
    ],
    throwOnError: false
  });"></script>
```

---

## 2. Quy cách viết công thức toán trong nội dung HTML

* **Công thức hiển thị inline (nằm cùng dòng văn bản):** Dùng cặp dấu `\(` và `\)`
  * Ví dụ: `<p>Khoảng cách \( d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} \)</p>`
* **Công thức khối (nằm riêng biệt thành dòng to ở giữa):** Dùng cặp dấu `$$` và `$$`
  * Ví dụ:
    ```html
    <p>$$ d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} = ((x_2 - x_1)^2 + (y_2 - y_1)^2)^{0.5} $$</p>
    ```

---

## 3. Lý do áp dụng
* Trình duyệt web mặc định không tự parse được cú pháp LaTeX (`\(... \)` hay `\sqrt{}`).
* Nếu thiếu KaTeX / MathJax, người học sẽ thấy nguyên chuỗi mã nguồn thô gây khó hiểu và mất thẩm mỹ.
* Thư viện KaTeX qua CDN jsDelivr có tốc độ tải siêu nhanh và hiển thị mượt mà trên cả máy tính lẫn điện thoại.
