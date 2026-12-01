"""
=============================================================================
ĐÁP ÁN CHUẨN MARK SCHEME: 9618/41/O/N/21 - Question 1
Chủ đề: Đệ quy (Recursion) vs Vòng lặp (Iteration)
=============================================================================
"""

# (a) Hàm đệ quy Unknown(X, Y) [3 điểm]
# Barem:
# - Header hàm và 2 tham số
# - Sử dụng đúng toán tử chia nguyên //
# - Code khớp chính xác mã giả
def Unknown(X: int, Y: int) -> int:
    if X < Y:
        print(f"  [Đệ quy print] X + Y = {X + Y}")
        return Unknown(X + 1, Y) * 2
    elif X == Y:
        return 1
    else:
        print(f"  [Đệ quy print] X + Y = {X + Y}")
        return Unknown(X - 1, Y) // 2


# (b) Hàm lặp IterativeUnknown(X, Y) [7 điểm]
# Barem:
# - Hàm nhận 2 tham số
# - Biến tích lũy Total khởi tạo là 1
# - Vòng lặp while X != Y
# - In (X + Y) mỗi lần lặp
# - Khi X < Y: Total * 2 và X = X + 1
# - Khi X > Y: Total // 2 và X = X - 1
# - Trả về Total sau vòng lặp
def IterativeUnknown(X: int, Y: int) -> int:
    Total = 1
    while X != Y:
        print(f"  [Lặp print] X + Y = {X + Y}")
        if X < Y:
            X = X + 1
            Total = Total * 2
        else:
            X = X - 1
            Total = Total // 2
    return Total


# (c) & (d) Kiểm thử 3 trường hợp trong main [4 điểm]
if __name__ == "__main__":
    test_cases = [
        (10, 15),
        (10, 10),
        (15, 10)
    ]

    print("=" * 60)
    print("KIỂM THỬ 1: HÀM ĐỆ QUY Unknown()")
    print("=" * 60)
    for x, y in test_cases:
        print(f"\n-> Gọi hàm với X = {x}, Y = {y}:")
        result = Unknown(x, y)
        print(f"   => KẾT QUẢ TRẢ VỀ: {result}")

    print("\n" + "=" * 60)
    print("KIỂM THỬ 2: HÀM VÒNG LẶP IterativeUnknown()")
    print("=" * 60)
    for x, y in test_cases:
        print(f"\n-> Gọi hàm với X = {x}, Y = {y}:")
        result = IterativeUnknown(x, y)
        print(f"   => KẾT QUẢ TRẢ VỀ: {result}")
    print("=" * 60)
