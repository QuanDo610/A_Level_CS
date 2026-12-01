"""
=============================================================================
BÀI TẬP LỚN PYTHON (CAPSTONE CHALLENGE - 45 PHÚT)
Môn học: Computer Science (Cambridge 9618 - Paper 4 Practical)
Chủ đề: Hệ thống Quản lý Đăng kiểm & Xếp hàng Tự động (Vehicle Inspection Station)
Thời gian làm bài: 45 phút | Tổng điểm: 25 điểm
=============================================================================

MỤC TIÊU:
Vận dụng tổng hợp toàn bộ kiến thức Python cốt lõi:
1. Lập trình hướng đối tượng OOP (Private attributes, Encapsulation, Methods)
2. Cấu trúc dữ liệu hàng đợi (Queue ADT trên mảng cố định)
3. Thuật toán Sắp xếp chèn (Insertion Sort)
4. Kỹ thuật Đệ quy (Recursive Binary Search)
5. Xử lý Tệp & Ngoại lệ (File I/O, try...except, FileNotFoundError)
=============================================================================
"""

# =============================================================================
# CÂU 1: THIẾT KẾ LỚP HƯỚNG ĐỐI TƯỢNG (OOP - 5 ĐIỂM)
# =============================================================================
class Vehicle:
    def __init__(self, plate: str, v_type: str, engine_cc: int, priority: int = 2):
        """
        Khởi tạo đối tượng Vehicle với các thuộc tính PRIVATE (tiền tố __):
        - __plate (str): Biển số xe (ví dụ: '29A-12345')
        - __v_type (str): Loại phương tiện ('Car', 'Truck', 'Bus')
        - __engine_cc (int): Dung tích động cơ (ví dụ: 2000)
        - __priority (int): Độ ưu tiên (1: Xe cứu thương/ưu tiên cao, 2: Bình thường, 3: Xe tải nặng)
          * Nếu priority không thuộc [1, 2, 3], hãy raise ValueError("Priority must be 1, 2, or 3")
        """
        # TODO: Viết mã khởi tạo tại đây
        pass

    # TODO: Viết các hàm getter:
    # get_plate() -> str
    # get_v_type() -> str
    # get_engine_cc() -> int
    # get_priority() -> int
    
    def __str__(self) -> str:
        """
        Trả về chuỗi định dạng:
        '[BIỂN SỐ] LOẠI - DUNG TÍCH cc (Ưu tiên: X)'
        Ví dụ: '[29A-88888] Car - 2500cc (Ưu tiên: 1)'
        """
        # TODO: Viết mã tại đây
        pass


# =============================================================================
# CÂU 2: CẤU TRÚC DỮ LIỆU HÀNG ĐỢI (QUEUE ADT - 6 ĐIỂM)
# =============================================================================
class InspectionStation:
    def __init__(self, capacity: int = 6):
        """
        Khởi tạo trạm đăng kiểm với hàng đợi cố định (Circular Queue):
        - __capacity (int): Sức chứa tối đa (mặc định 6 xe)
        - __queue (list): Mảng khởi tạo kích thước capacity với giá trị ban đầu là None
        - __head (int): Con trỏ đầu hàng đợi (khởi tạo: 0)
        - __tail (int): Con trỏ đuôi hàng đợi (khởi tạo: -1)
        - __num_items (int): Số lượng xe hiện có (khởi tạo: 0)
        """
        # TODO: Viết mã tại đây
        pass

    def is_full(self) -> bool:
        # TODO: Trả về True nếu hàng đợi đã đầy
        pass

    def is_empty(self) -> bool:
        # TODO: Trả về True nếu hàng đợi rỗng
        pass

    def enqueue(self, vehicle: Vehicle) -> bool:
        """
        Thêm một phương tiện vào hàng đợi:
        - Nếu đầy: in thông báo lỗi và trả về False
        - Nếu chưa đầy: tăng tail (xoay vòng bằng modulo %), gán vehicle, tăng num_items và trả về True
        """
        # TODO: Viết mã tại đây
        pass

    def dequeue(self) -> Vehicle:
        """
        Lấy phương tiện ở đầu hàng ra kiểm định:
        - Nếu rỗng: in thông báo lỗi và trả về None
        - Nếu có xe: lấy xe ở head, tăng head (xoay vòng bằng modulo %), giảm num_items và trả về đối tượng xe
        """
        # TODO: Viết mã tại đây
        pass


# =============================================================================
# CÂU 3: THUẬT TOÁN SẮP XẾP CHÈN (INSERTION SORT - 4 ĐIỂM)
# =============================================================================
def insertion_sort_by_engine(vehicles: list) -> list:
    """
    Sắp xếp danh sách xe theo thứ tự DUNG TÍCH ĐỘNG CƠ (engine_cc) TĂNG DẦN
    bằng thuật toán SẮP XẾP CHÈN (Insertion Sort - Chương 23).
    LƯU Ý: Không dùng hàm sort() hoặc sorted() có sẵn của Python!
    """
    # TODO: Viết thuật toán Insertion Sort tại đây
    pass


# =============================================================================
# CÂU 4: THUẬT TOÁN TÌM KIẾM ĐỆ QUY (RECURSIVE SEARCH - 5 ĐIỂM)
# =============================================================================
def recursive_binary_search_plate(vehicles: list, low: int, high: int, target_plate: str) -> int:
    """
    Tìm kiếm nhị phân BẰNG ĐỆ QUY theo BIỂN SỐ XE (target_plate).
    Giả định danh sách vehicles đã được sắp xếp tăng dần theo plate.
    - Base Case 1: low > high -> không tìm thấy, trả về -1
    - Base Case 2: plate tại mid == target_plate -> trả về vị trí mid
    - Recursive Step: gọi đệ quy nửa trái hoặc nửa phải
    """
    # TODO: Viết hàm đệ quy tại đây
    pass


# =============================================================================
# CÂU 5: XỬ LÝ FILE & CHƯƠNG TRÌNH CHÍNH (FILE I/O & MAIN - 5 ĐIỂM)
# =============================================================================
def load_vehicles_from_file(filename: str) -> list:
    """
    Đọc dữ liệu từ file văn bản filename (mỗi dòng: plate,v_type,engine_cc,priority)
    Yêu cầu:
    - Bắt ngoại lệ FileNotFoundError nếu file không tồn tại, in cảnh báo và trả về danh sách rỗng.
    - Bỏ qua các dòng trống hoặc dòng lỗi cú pháp.
    - Trả về danh sách các đối tượng Vehicle.
    """
    # TODO: Viết mã đọc file và xử lý ngoại lệ tại đây
    pass

def save_report_to_file(filename: str, processed_vehicles: list):
    """
    Ghi báo cáo các xe đã hoàn thành đăng kiểm ra file filename dưới dạng bảng:
    STT | BIỂN SỐ | LOẠI XE | DUNG TÍCH | LỆ PHÍ
    (Quy ước lệ phí: engine_cc * 1.5 nghìn VND)
    """
    # TODO: Viết mã ghi file báo cáo tại đây
    pass


# =============================================================================
# TEST CHƯƠNG TRÌNH
# =============================================================================
if __name__ == "__main__":
    print("=== BẮT ĐẦU CHẠY THỬ NGHIỆM TRẠM ĐĂNG KIỂM ===")
    
    # 1. Nạp danh sách xe từ file vehicles_input.txt
    vehicles = load_vehicles_from_file("vehicles_input.txt")
    print(f"-> Đã đọc {len(vehicles)} xe từ file.")

    # 2. Đưa các xe vào hàng đợi trạm kiểm định
    station = InspectionStation(capacity=5)
    for v in vehicles:
        station.enqueue(v)

    # 3. Tiến hành kiểm định (Dequeue) 3 xe
    inspected = []
    print("\n--- Tiến hành kiểm định ---")
    for _ in range(3):
        v = station.dequeue()
        if v:
            print(f"Đã duyệt xong: {v}")
            inspected.append(v)

    # 4. Sắp xếp các xe đã kiểm định theo dung tích động cơ bằng Insertion Sort
    sorted_vehicles = insertion_sort_by_engine(inspected)
    print("\n--- Danh sách xe đã duyệt (Sắp xếp theo Engine CC tăng dần) ---")
    for v in sorted_vehicles:
        print(v)

    # 5. Lưu báo cáo ra file inspection_report.txt
    save_report_to_file("inspection_report.txt", sorted_vehicles)
    print("\n-> Đã lưu báo cáo vào 'inspection_report.txt'")
