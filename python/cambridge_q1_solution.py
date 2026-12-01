"""
=============================================================================
ĐÁP ÁN CHUẨN MARK SCHEME: 9618/41/O/N/22 - Question 1
Chủ đề: File I/O, Array, Linear Search Counter, Bubble Sort
=============================================================================
"""

# (a) Khai báo mảng 1D 20 phần tử [2 điểm]
# Barem: 1 mark for global DataArray, 1 mark for elements initialized
DataArray = [0 for _ in range(20)]

# (b) Thủ tục ReadFile() [5 điểm]
# Barem:
# - Header thủ tục def ReadFile()
# - Mở file 'IntegerData.txt' đọc 'r'
# - Vòng lặp đọc và ép kiểu sang int
# - Lưu vào mảng và đóng file
# - Bắt lỗi try...except IOError / FileNotFoundError
def ReadFile():
    global DataArray
    try:
        filename = "IntegerData.txt"
        file = open(filename, "r")
        for i in range(len(DataArray)):
            line = file.readline().strip()
            if line:
                DataArray[i] = int(line)
        file.close()
        print("✅ Đã đọc thành công dữ liệu từ file vào DataArray.")
    except (IOError, FileNotFoundError):
        print("❌ Lỗi: Không tìm thấy file 'IntegerData.txt'!")

# (c) Hàm FindValues() [5 điểm]
# Barem:
# - Nhập dữ liệu và ép kiểu int
# - Vòng lặp kiểm tra khoảng 1 đến 100
# - Duyệt mảng so sánh bằng ==
# - Tăng biến đếm và return
def FindValues() -> int:
    global DataArray
    data_to_find = -1
    while data_to_find < 1 or data_to_find > 100:
        try:
            data_to_find = int(input("Nhập số cần tìm (từ 1 đến 100): "))
            if data_to_find < 1 or data_to_find > 100:
                print("Số không hợp lệ! Vui lòng nhập số từ 1 đến 100.")
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

    total = 0
    for val in DataArray:
        if val == data_to_find:
            total += 1
    return total

# (e) Thủ tục BubbleSort() [4 điểm]
# Barem:
# - Header thủ tục
# - Vòng lặp ngoài đúng N - 1
# - Vòng lặp trong đúng N - I - 1
# - Hoán đổi phần tử và in mảng
def BubbleSort():
    global DataArray
    n = len(DataArray)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if DataArray[j] > DataArray[j + 1]:
                DataArray[j], DataArray[j + 1] = DataArray[j + 1], DataArray[j]
    print("\n📊 Mảng DataArray sau khi sắp xếp Bubble Sort:")
    print(DataArray)

# (d) Chương trình chính [2 điểm]
if __name__ == "__main__":
    ReadFile()
    
    # Giả lập nhập số 45 để test (xuất hiện 5 lần trong file)
    print("\n--- Kiểm thử tìm kiếm ---")
    occurrences = FindValues()
    print(f"-> Số này xuất hiện {occurrences} lần trong mảng.")
    
    print("\n--- Tiến hành sắp xếp Bubble Sort ---")
    BubbleSort()
