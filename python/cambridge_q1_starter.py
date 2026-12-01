"""
=============================================================================
ĐỀ THI CAMBRIDGE 9618 PAPER 4 - BÀI THỰC HÀNH SỐ 1 (KHÔNG OOP)
Nguồn gốc: Trích từ đề thi chính thức 9618/41/O/N/22 - Question 1
Chủ đề: File I/O, Array, Linear Search Counter, Bubble Sort
Thời gian gợi ý: 20 - 25 phút | Tổng điểm: 18 điểm
=============================================================================

MÔ TẢ BÀI TOÁN:
Tệp 'IntegerData.txt' lưu trữ các số nguyên từ 1 đến 100.
Chương trình yêu cầu đọc dữ liệu này vào mảng, tìm kiếm và sắp xếp.
=============================================================================
"""

# =============================================================================
# (a) Khai báo biến toàn cục (Global Variable) DataArray là mảng 1 chiều
#     chứa 20 số nguyên, khởi tạo giá trị ban đầu là 0. [2 điểm]
# =============================================================================
DataArray = [0 for _ in range(20)]


# =============================================================================
# (b) Viết thủ tục ReadFile():
#     - Mở tệp 'IntegerData.txt' ở chế độ đọc ('r')
#     - Đọc lần lượt 20 số từ tệp và lưu vào DataArray
#     - Đóng tệp hợp lý
#     - Bắt ngoại lệ IOError / FileNotFoundError nếu không tìm thấy tệp [5 điểm]
# =============================================================================
def ReadFile():
    # TODO: Viết mã tại đây
    pass


# =============================================================================
# (c) Viết hàm FindValues():
#     - Yêu cầu người dùng nhập vào một số nguyên cần tìm trong khoảng [1, 100]
#     - Bắt buộc kiểm tra hợp lệ (Validation): nếu nhập < 1 hoặc > 100 thì bắt nhập lại
#     - Duyệt qua DataArray, đếm số lần số đó xuất hiện
#     - Trả về số lần xuất hiện (Total count) [5 điểm]
# =============================================================================
def FindValues() -> int:
    # TODO: Viết mã tại đây
    pass


# =============================================================================
# (e) Viết thủ tục BubbleSort():
#     - Sắp xếp DataArray theo thứ tự TĂNG DẦN bằng thuật toán Sắp xếp nổi bọt
#     - In nội dung mảng sau khi sắp xếp [4 điểm]
# =============================================================================
def BubbleSort():
    # TODO: Viết mã tại đây
    pass


# =============================================================================
# (d) Chương trình chính (Main Program):
#     - Gọi ReadFile()
#     - Gọi FindValues() và in ra thông báo: 'Số này xuất hiện X lần'
#     - Gọi BubbleSort() để sắp xếp mảng [2 điểm]
# =============================================================================
if __name__ == "__main__":
    # TODO: Viết mã kiểm thử tại đây
    pass
