"""
=============================================================================
ĐỀ THI CAMBRIDGE 9618 PAPER 4 - BÀI THỰC HÀNH SỐ 2 (KHÔNG OOP)
Nguồn gốc: Trích từ đề thi chính thức 9618/41/O/N/21 - Question 1
Chủ đề: Đệ Quy (Recursion) vs Vòng Lặp Lặp (Iteration)
Thời gian gợi ý: 15 - 20 phút | Tổng điểm: 14 điểm
=============================================================================

MÔ TẢ BÀI TOÁN:
Cho đoạn mã giả (Pseudocode) của hàm đệ quy Unknown() như sau:

FUNCTION Unknown(BYVAL X, BYVAL Y : INTEGER) RETURNS INTEGER
  IF X < Y THEN
    OUTPUT X + Y
    RETURN (Unknown(X + 1, Y) * 2)
  ELSE
    IF X = Y THEN
      RETURN 1
    ELSE
      OUTPUT X + Y
      RETURN (Unknown(X - 1, Y) DIV 2)
    ENDIF
  ENDIF
ENDFUNCTION

Ghi chú: Toán tử DIV trong mã giả là phép chia lấy phần nguyên (trong Python là //).
=============================================================================
"""

# =============================================================================
# (a) Viết mã Python cho hàm đệ quy Unknown(x, y) dựa trên mã giả trên. [3 điểm]
# =============================================================================
def Unknown(x: int, y: int) -> int:
    # TODO: Viết mã đệ quy tại đây
    pass


# =============================================================================
# (b) Viết hàm IterativeUnknown(x, y) viết lại logic trên nhưng dùng VÒNG LẶP
#     (While hoặc For), KHÔNG ĐƯỢC gọi đệ quy! [7 điểm]
# =============================================================================
def IterativeUnknown(x: int, y: int) -> int:
    # TODO: Viết hàm lặp tại đây
    pass


# =============================================================================
# (c) Chương trình chính (Main Program):
#     Gọi cả hai hàm với 3 bộ tham số kiểm thử sau và in kết quả:
#     1. x = 10, y = 15
#     2. x = 10, y = 10
#     3. x = 15, y = 10 [4 điểm]
# =============================================================================
if __name__ == "__main__":
    test_cases = [(10, 15), (10, 10), (15, 10)]
    
    print("=== KIỂM THỬ HÀM ĐỆ QUY Unknown() ===")
    # TODO: Duyệt qua test_cases và in kết quả
    
    print("\n=== KIỂM THỬ HÀM LẶP IterativeUnknown() ===")
    # TODO: Duyệt qua test_cases và in kết quả để so sánh
