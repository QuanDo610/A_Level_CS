"""
=============================================================================
BÀI TẬP LỚN PYTHON: KHÔNG DÙNG HƯỚNG ĐỐI TƯỢNG (PROCEDURAL ONLY - 45 PHÚT)
Chủ đề: Hệ thống Phân tích Nhật ký Máy chủ & An ninh Mạng (Server Log Analyzer)
Môn học: Computer Science 9618
Thời gian làm bài: 45 phút | Tổng điểm: 25 điểm
=============================================================================

MỤC TIÊU:
Vận dụng tổng hợp toàn bộ kỹ năng lập trình hướng thủ tục (Procedural Programming):
- Cấu trúc dữ liệu: List, Tuple, Dictionary, Set
- Xử lý chuỗi và làm sạch dữ liệu
- Thuật toán Sắp xếp (Insertion Sort trên danh sách Tuples)
- Thuật toán Tìm kiếm Nhị phân Đệ quy (Recursive Binary Search)
- Đọc/Ghi File & Xử lý Ngoại lệ (try...except, FileNotFoundError, ValueError)
* LƯU Ý BẮT BUỘC: KHÔNG ĐƯỢC TẠO CLASS (KHÔNG OOP)!
=============================================================================
"""

# =============================================================================
# CÂU 1: ĐỌC & LÀM SẠCH DỮ LIỆU LOG (FILE I/O & EXCEPTION - 5 ĐIỂM)
# =============================================================================
def parse_logs(filename: str) -> list:
    """
    Đọc tệp log máy chủ (mỗi dòng có định dạng: timestamp,ip,status_code,bytes_sent,method).
    Ví dụ: '08:12:01,192.168.1.45,200,1450,GET'

    Yêu cầu:
    1. Bắt ngoại lệ FileNotFoundError nếu tệp không tồn tại, in thông báo và trả về [].
    2. Sử dụng 'with open(filename, "r", encoding="utf-8") as f:'.
    3. Bỏ qua các dòng trống.
    4. Tách các trường bằng dấu phẩy. Bỏ qua các dòng không đủ 5 trường hoặc chứa dữ liệu
       không thể chuyển thành số (status_code, bytes_sent). Dùng try...except ValueError.
    5. Mỗi dòng hợp lệ chuyển thành một Dictionary:
       {
           "time": timestamp,
           "ip": ip,
           "status": int(status_code),
           "bytes": int(bytes_sent),
           "method": method
       }
    6. Trả về danh sách chứa các Dictionary này.
    """
    # TODO: Viết mã xử lý tại đây
    pass


# =============================================================================
# CÂU 2: TỔNG HỢP & PHÂN TÍCH TẬP HỢP (SETS & DICTIONARIES - 5 ĐIỂM)
# =============================================================================
def analyze_traffic(log_data: list, blocked_ips: set) -> tuple:
    """
    Phân tích dữ liệu log và trả về một bộ giá trị (Tuple) gồm 3 phần tử:
    (traffic_by_ip, error_by_ip, suspicious_ips)

    Yêu cầu:
    1. traffic_by_ip (Dictionary): Tổng số bytes truyền tải của từng IP.
       Cấu trúc: {ip: tổng_bytes}
    2. error_by_ip (Dictionary): Đếm số lần gặp mã lỗi (status_code >= 400) của từng IP.
       Cấu trúc: {ip: số_lần_lỗi} (Chỉ ghi nhận nếu IP có lỗi > 0)
    3. suspicious_ips (Set): Tìm các IP độc hại đã xuất hiện trong log bằng phép toán
       GIAO TẬP HỢP (&) giữa tập các IP trong log và tập blocked_ips truyền vào.
    """
    # TODO: Viết mã xử lý tại đây
    pass


# =============================================================================
# CÂU 3: SẮP XẾP CHÈN (INSERTION SORT KHÔNG DÙNG THƯ VIỆN - 5 ĐIỂM)
# =============================================================================
def insertion_sort_traffic(ip_summary: list) -> list:
    """
    Nhận vào danh sách các Tuple: [(ip_1, total_bytes_1), (ip_2, total_bytes_2), ...]
    Sắp xếp danh sách theo TOTAL_BYTES GIẢM DẦN (từ IP tốn nhiều băng thông nhất đến ít nhất).

    YÊU CẦU BẮT BUỘC:
    - Phải cài đặt thuật toán SẮP XẾP CHÈN (Insertion Sort).
    - KHÔNG ĐƯỢC dùng hàm sort(), sorted() hay reverse() có sẵn của Python!
    - Trả về danh sách đã được sắp xếp.
    """
    # TODO: Viết thuật toán Insertion Sort tại đây
    pass


# =============================================================================
# CÂU 4: TÌM KIẾM NHỊ PHÂN ĐỆ QUY (RECURSION & BINARY SEARCH - 5 ĐIỂM)
# =============================================================================
def recursive_binary_search_ip(sorted_ip_list: list, low: int, high: int, target_ip: str) -> int:
    """
    Tìm kiếm target_ip trong sorted_ip_list (danh sách các địa chỉ IP đã sắp xếp theo thứ tự bảng chữ cái).
    
    YÊU CẦU BẮT BUỘC:
    - Cài đặt bằng ĐỆ QUY (Recursion).
    - Base Case 1: low > high -> Không tìm thấy, trả về -1.
    - Base Case 2: sorted_ip_list[mid] == target_ip -> Tìm thấy, trả về mid.
    - Recursive Step: Chia đôi không gian tìm kiếm và gọi đệ quy nửa trái hoặc nửa phải.
    """
    # TODO: Viết hàm đệ quy tại đây
    pass


# =============================================================================
# CÂU 5: XUẤT BÁO CÁO AN NINH MẠNG (FILE REPORTING - 5 ĐIỂM)
# =============================================================================
def export_security_report(filename: str, total_requests: int, sorted_traffic: list, 
                           errors: dict, suspicious: set):
    """
    Ghi báo cáo an ninh mạng tổng kết ra file filename.
    Định dạng báo cáo:
    =================================================================
                     BÁO CÁO AN NINH HỆ THỐNG MÁY CHỦ
    =================================================================
    Tổng số yêu cầu xử lý : ...
    Tổng lưu lượng mạng    : ... KB (Tổng bytes // 1024)
    Cảnh báo IP nằm trong Blacklist: ... (in các IP trong suspicious)

    BẢNG XẾP HẠNG LƯU LƯỢNG IP (TOP BANDWIDTH CONSUMERS):
    STT  | ĐỊA CHỈ IP      | LƯU LƯỢNG (BYTES) | SỐ LỖI (>=400)
    -----------------------------------------------------------------
    ... in từng dòng định dạng F-string căn lề thẳng hàng ...
    =================================================================
    """
    # TODO: Viết mã ghi báo cáo ra file tại đây
    pass


# =============================================================================
# CHƯƠNG TRÌNH KIỂM THỬ (MAIN DRIVER)
# =============================================================================
if __name__ == "__main__":
    print("=== BẮT ĐẦU CHƯƠNG TRÌNH PHÂN TÍCH NHẬT KÝ MÁY CHỦ ===")

    # 1. Đọc file log
    logs = parse_logs("server_logs.txt")
    print(f"-> Đã đọc và làm sạch thành công {len(logs)} bản ghi log.")

    # 2. Định nghĩa danh sách đen IP (Blacklist) và phân tích
    blacklist = {"10.0.0.99", "172.16.0.5", "198.51.100.2"}
    traffic_by_ip, error_by_ip, suspicious_ips = analyze_traffic(logs, blacklist)
    
    print(f"-> Phát hiện {len(suspicious_ips)} IP khả nghi xâm nhập: {suspicious_ips}")

    # 3. Chuyển đổi traffic_by_ip thành danh sách tuple và sắp xếp bằng Insertion Sort
    traffic_list = list(traffic_by_ip.items())  # [('192.168.1.45', 7270), ...]
    sorted_traffic = insertion_sort_traffic(traffic_list)
    
    print("\n--- Top 3 địa chỉ IP tiêu tốn băng thông nhất ---")
    for ip, b in sorted_traffic[:3]:
        print(f"  • {ip:<15} : {b:>7,d} bytes")

    # 4. Tìm kiếm nhị phân đệ quy địa chỉ IP
    all_unique_ips = sorted(list(traffic_by_ip.keys()))  # Danh sách IP đã sắp xếp
    search_target = "10.0.0.99"
    found_idx = recursive_binary_search_ip(all_unique_ips, 0, len(all_unique_ips) - 1, search_target)
    
    if found_idx != -1:
        print(f"\n✅ Tìm thấy IP mục tiêu '{search_target}' tại chỉ số {found_idx} trong danh mục IP.")
    else:
        print(f"\n❌ Không tìm thấy IP mục tiêu '{search_target}'!")

    # 5. Xuất file báo cáo an ninh
    report_file = "security_report.txt"
    export_security_report(report_file, len(logs), sorted_traffic, error_by_ip, suspicious_ips)
    print(f"\n-> Báo cáo kiểm toán đã được ghi thành công vào '{report_file}'.")
