"""
=============================================================================
ĐÁP ÁN MẪU & BẢNG GIẢI THÍCH CHI TIẾT
BÀI TẬP LỚN PYTHON (CAPSTONE CHALLENGE - 45 PHÚT)
Chủ đề: Vehicle Inspection Station (Cambridge 9618 Paper 4)
=============================================================================
"""

# =============================================================================
# CÂU 1: THIẾT KẾ LỚP HƯỚNG ĐỐI TƯỢNG (OOP - 5 ĐIỂM)
# =============================================================================
class Vehicle:
    def __init__(self, plate: str, v_type: str, engine_cc: int, priority: int = 2):
        if priority not in [1, 2, 3]:
            raise ValueError(f"Priority không hợp lệ ({priority}). Phải là 1, 2 hoặc 3!")
        
        self.__plate = plate.strip()
        self.__v_type = v_type.strip()
        self.__engine_cc = int(engine_cc)
        self.__priority = priority

    def get_plate(self) -> str:
        return self.__plate

    def get_v_type(self) -> str:
        return self.__v_type

    def get_engine_cc(self) -> int:
        return self.__engine_cc

    def get_priority(self) -> int:
        return self.__priority

    def __str__(self) -> str:
        priority_label = {1: "Cao (Ưu tiên)", 2: "Bình thường", 3: "Xe tải nặng"}
        return f"[{self.__plate}] {self.__v_type:6s} - {self.__engine_cc:4d}cc | Mức: {priority_label.get(self.__priority, self.__priority)}"


# =============================================================================
# CÂU 2: CẤU TRÚC DỮ LIỆU HÀNG ĐỢI (QUEUE ADT - 6 ĐIỂM)
# =============================================================================
class InspectionStation:
    def __init__(self, capacity: int = 6):
        self.__capacity = capacity
        self.__queue = [None] * capacity
        self.__head = 0
        self.__tail = -1
        self.__num_items = 0

    def is_full(self) -> bool:
        return self.__num_items == self.__capacity

    def is_empty(self) -> bool:
        return self.__num_items == 0

    def enqueue(self, vehicle: Vehicle) -> bool:
        if self.is_full():
            print(f"⚠️ Trạm kiểm định đã đầy ({self.__capacity}/{self.__capacity})! Không thể nhận thêm xe {vehicle.get_plate()}.")
            return False
        
        self.__tail = (self.__tail + 1) % self.__capacity  # Circular wrap-around
        self.__queue[self.__tail] = vehicle
        self.__num_items += 1
        return True

    def dequeue(self) -> Vehicle:
        if self.is_empty():
            print("⚠️ Hàng đợi rỗng, không có phương tiện nào đang chờ kiểm định!")
            return None
        
        vehicle = self.__queue[self.__head]
        self.__queue[self.__head] = None  # Xóa tham chiếu ô nhớ
        self.__head = (self.__head + 1) % self.__capacity  # Circular wrap-around
        self.__num_items -= 1
        return vehicle


# =============================================================================
# CÂU 3: THUẬT TOÁN SẮP XẾP CHÈN (INSERTION SORT - 4 ĐIỂM)
# =============================================================================
def insertion_sort_by_engine(vehicles: list) -> list:
    """
    Sắp xếp danh sách xe theo engine_cc tăng dần.
    Độ phức tạp: O(n) tốt nhất, O(n^2) xấu nhất, Bộ nhớ O(1).
    """
    arr = list(vehicles)  # Tạo bản sao tránh sửa trực tiếp danh sách gốc
    for i in range(1, len(arr)):
        key_vehicle = arr[i]
        key_cc = key_vehicle.get_engine_cc()
        j = i - 1
        
        while j >= 0 and arr[j].get_engine_cc() > key_cc:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key_vehicle
    return arr


# =============================================================================
# CÂU 4: THUẬT TOÁN TÌM KIẾM ĐỆ QUY (RECURSIVE BINARY SEARCH - 5 ĐIỂM)
# =============================================================================
def recursive_binary_search_plate(vehicles: list, low: int, high: int, target_plate: str) -> int:
    """
    Tìm kiếm nhị phân đệ quy theo biển số xe.
    Độ phức tạp: O(log n).
    """
    if low > high:
        return -1  # Base Case 1: Không tìm thấy
    
    mid = (low + high) // 2
    mid_plate = vehicles[mid].get_plate()
    
    if mid_plate == target_plate:
        return mid  # Base Case 2: Tìm thấy tại vị trí mid
    elif mid_plate < target_plate:
        return recursive_binary_search_plate(vehicles, mid + 1, high, target_plate)
    else:
        return recursive_binary_search_plate(vehicles, low, mid - 1, target_plate)


# =============================================================================
# CÂU 5: XỬ LÝ FILE & CHƯƠNG TRÌNH CHÍNH (FILE I/O & MAIN - 5 ĐIỂM)
# =============================================================================
def load_vehicles_from_file(filename: str) -> list:
    vehicles = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, start=1):
                clean_line = line.strip()
                if not clean_line:
                    continue
                parts = clean_line.split(",")
                if len(parts) == 4:
                    plate, v_type, cc, priority = parts
                    try:
                        v = Vehicle(plate, v_type, int(cc), int(priority))
                        vehicles.append(v)
                    except ValueError as ve:
                        print(f"⚠️ Dòng {line_no} lỗi dữ liệu: {ve}")
                else:
                    print(f"⚠️ Dòng {line_no} sai định dạng: {clean_line}")
    except FileNotFoundError:
        print(f"❌ Không tìm thấy file: '{filename}'! Vui lòng kiểm tra lại đường dẫn.")
    return vehicles

def save_report_to_file(filename: str, processed_vehicles: list):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("=" * 65 + "\n")
            f.write("         BÁO CÁO PHƯƠNG TIỆN ĐÃ HOÀN THÀNH ĐĂNG KIỂM\n")
            f.write("=" * 65 + "\n")
            f.write(f"{'STT':<4} | {'BIỂN SỐ':<12} | {'LOẠI XE':<8} | {'DUNG TÍCH':<10} | {'LỆ PHÍ (VNĐ)':<15}\n")
            f.write("-" * 65 + "\n")
            
            total_fee = 0
            for idx, v in enumerate(processed_vehicles, start=1):
                fee = int(v.get_engine_cc() * 1.5 * 1000)
                total_fee += fee
                f.write(f"{idx:<4} | {v.get_plate():<12} | {v.get_v_type():<8} | {v.get_engine_cc():>5} cc   | {fee:>12,d} đ\n")
            
            f.write("=" * 65 + "\n")
            f.write(f"TỔNG SỐ PHƯƠNG TIỆN: {len(processed_vehicles)} xe\n")
            f.write(f"TỔNG THU LỆ PHÍ:     {total_fee:,d} VNĐ\n")
            f.write("=" * 65 + "\n")
    except IOError as e:
        print(f"❌ Lỗi ghi file '{filename}': {e}")


# =============================================================================
# CHƯƠNG TRÌNH KIỂM THỬ TỔNG HỢP
# =============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("      HỆ THỐNG KIỂM THỬ TRẠM ĐĂNG KIỂM XE TỰ ĐỘNG")
    print("=" * 60)

    # 1. Đọc file
    vehicles = load_vehicles_from_file("vehicles_input.txt")
    print(f"✅ Đã nạp thành công {len(vehicles)} phương tiện từ file.")

    # 2. Xếp vào hàng đợi
    station = InspectionStation(capacity=5)
    print("\n--- Đưa xe vào hàng đợi (Queue) ---")
    for v in vehicles:
        added = station.enqueue(v)
        if added:
            print(f" + Nhận vào hàng chờ: {v.get_plate()}")

    # 3. Kiểm định lần lượt 3 xe
    inspected = []
    print("\n--- Bắt đầu quy trình kiểm định ---")
    for _ in range(3):
        v = station.dequeue()
        if v:
            print(f" -> Đang kiểm định xe: {v.get_plate()} ({v.get_v_type()})")
            inspected.append(v)

    # 4. Sắp xếp xe đã kiểm định bằng Insertion Sort
    print("\n--- Sắp xếp xe đã kiểm định theo Dung Tích (Insertion Sort) ---")
    sorted_by_cc = insertion_sort_by_engine(inspected)
    for v in sorted_by_cc:
        print(f"  • {v}")

    # 5. Thử nghiệm Tìm kiếm Nhị phân Đệ quy
    # Cần sắp xếp theo biển số trước khi Binary Search
    sorted_by_plate = sorted(vehicles, key=lambda x: x.get_plate())
    target = "30F-99999"
    print(f"\n--- Tìm kiếm xe '{target}' bằng Binary Search đệ quy ---")
    found_idx = recursive_binary_search_plate(sorted_by_plate, 0, len(sorted_by_plate) - 1, target)
    if found_idx != -1:
        print(f"✅ Tìm thấy xe tại vị trí {found_idx}: {sorted_by_plate[found_idx]}")
    else:
        print(f"❌ Không tìm thấy xe {target}!")

    # 6. Ghi file báo cáo
    save_report_to_file("inspection_report.txt", sorted_by_cc)
    print("\n✅ Đã xuất báo cáo chi tiết ra file 'inspection_report.txt'.")
    print("=" * 60)
