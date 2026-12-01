"""
=============================================================================
ĐÁP ÁN MẪU HOÀN CHỈNH & GIẢI THÍCH CHI TIẾT
BÀI TẬP LỚN PYTHON: KHÔNG DÙNG HƯỚNG ĐỐI TƯỢNG (PROCEDURAL ONLY - 45 PHÚT)
Chủ đề: Server Log Analyzer & Threat Detection
=============================================================================
"""

# =============================================================================
# CÂU 1: ĐỌC & LÀM SẠCH DỮ LIỆU LOG (FILE I/O & EXCEPTION - 5 ĐIỂM)
# =============================================================================
def parse_logs(filename: str) -> list:
    cleaned_records = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line_no, raw_line in enumerate(f, start=1):
                line = raw_line.strip()
                if not line:
                    continue  # Bỏ qua dòng trống
                
                parts = line.split(",")
                if len(parts) != 5:
                    # Bỏ qua dòng không đúng số trường
                    continue
                
                timestamp, ip, status_str, bytes_str, method = parts
                
                # Kiểm tra và ép kiểu số an toàn
                try:
                    status_code = int(status_str)
                    bytes_sent = int(bytes_str)
                    record = {
                        "time": timestamp.strip(),
                        "ip": ip.strip(),
                        "status": status_code,
                        "bytes": bytes_sent,
                        "method": method.strip()
                    }
                    cleaned_records.append(record)
                except ValueError:
                    # Dòng chứa dữ liệu số không hợp lệ (ví dụ: 'NaN_bytes')
                    continue
    except FileNotFoundError:
        print(f"❌ Lỗi: Không tìm thấy file nhật ký '{filename}'!")
    return cleaned_records


# =============================================================================
# CÂU 2: TỔNG HỢP & PHÂN TÍCH TẬP HỢP (SETS & DICTIONARIES - 5 ĐIỂM)
# =============================================================================
def analyze_traffic(log_data: list, blocked_ips: set) -> tuple:
    traffic_by_ip = {}
    error_by_ip = {}
    log_ips_set = set()

    for entry in log_data:
        ip = entry["ip"]
        bytes_sent = entry["bytes"]
        status = entry["status"]

        # Tập hợp các IP duy nhất
        log_ips_set.add(ip)

        # 1. Tính tổng lưu lượng bytes theo IP
        traffic_by_ip[ip] = traffic_by_ip.get(ip, 0) + bytes_sent

        # 2. Đếm số lần mã lỗi HTTP >= 400
        if status >= 400:
            error_by_ip[ip] = error_by_ip.get(ip, 0) + 1

    # 3. Phép giao tập hợp tìm IP nằm trong blacklist
    suspicious_ips = log_ips_set & blocked_ips

    return traffic_by_ip, error_by_ip, suspicious_ips


# =============================================================================
# CÂU 3: SẮP XẾP CHÈN (INSERTION SORT KHÔNG DÙNG THƯ VIỆN - 5 ĐIỂM)
# =============================================================================
def insertion_sort_traffic(ip_summary: list) -> list:
    """
    Sắp xếp danh sách tuple (ip, bytes) theo số bytes GIẢM DẦN bằng Insertion Sort.
    """
    arr = list(ip_summary)  # Sao chép danh sách
    for i in range(1, len(arr)):
        key_tuple = arr[i]
        key_bytes = key_tuple[1]
        j = i - 1

        # Dời các phần tử có bytes NHỎ HƠN key_bytes về sau (để xếp GIẢM DẦN)
        while j >= 0 and arr[j][1] < key_bytes:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key_tuple
    return arr


# =============================================================================
# CÂU 4: TÌM KIẾM NHỊ PHÂN ĐỆ QUY (RECURSION & BINARY SEARCH - 5 ĐIỂM)
# =============================================================================
def recursive_binary_search_ip(sorted_ip_list: list, low: int, high: int, target_ip: str) -> int:
    """
    Tìm kiếm nhị phân đệ quy theo địa chỉ IP.
    """
    if low > high:
        return -1  # Base Case 1: Không tìm thấy
    
    mid = (low + high) // 2
    mid_ip = sorted_ip_list[mid]

    if mid_ip == target_ip:
        return mid  # Base Case 2: Tìm thấy tại vị trí mid
    elif mid_ip < target_ip:
        return recursive_binary_search_ip(sorted_ip_list, mid + 1, high, target_ip)
    else:
        return recursive_binary_search_ip(sorted_ip_list, low, mid - 1, target_ip)


# =============================================================================
# CÂU 5: XUẤT BÁO CÁO AN NINH MẠNG (FILE REPORTING - 5 ĐIỂM)
# =============================================================================
def export_security_report(filename: str, total_requests: int, sorted_traffic: list, 
                           errors: dict, suspicious: set):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("=" * 68 + "\n")
            f.write("           BÁO CÁO GIÁM SÁT AN NINH HỆ THỐNG MÁY CHỦ\n")
            f.write("=" * 68 + "\n")
            
            total_bytes = sum(b for _, b in sorted_traffic)
            f.write(f"Tổng số yêu cầu hợp lệ xử lý: {total_requests} requests\n")
            f.write(f"Tổng lưu lượng mạng tiêu thụ  : {total_bytes:,d} Bytes ({total_bytes / 1024:.2f} KB)\n")
            
            if suspicious:
                f.write(f"CẢNH BÁO: Phát hiện {len(suspicious)} IP trong Danh Sách Đen (Blacklist):\n")
                for s_ip in suspicious:
                    f.write(f"   🚨 {s_ip} (Lỗi: {errors.get(s_ip, 0)} lần, Lưu lượng: {dict(sorted_traffic).get(s_ip, 0):,d} Bytes)\n")
            else:
                f.write("Trạng thái: An toàn (Không phát hiện IP trong Blacklist)\n")
            
            f.write("\n" + "-" * 68 + "\n")
            f.write(f"{'STT':<4} | {'ĐỊA CHỈ IP':<18} | {'LƯU LƯỢNG (BYTES)':<18} | {'SỐ MÃ LỖI (>=400)':<16}\n")
            f.write("-" * 68 + "\n")
            
            for idx, (ip, bytes_val) in enumerate(sorted_traffic, start=1):
                err_count = errors.get(ip, 0)
                warning_flag = " ⚠️" if err_count > 0 else ""
                f.write(f"{idx:<4} | {ip:<18} | {bytes_val:>14,d} B   | {err_count:>5d}{warning_flag}\n")
            
            f.write("=" * 68 + "\n")
    except IOError as e:
        print(f"❌ Lỗi ghi tệp báo cáo '{filename}': {e}")


# =============================================================================
# CHƯƠNG TRÌNH KIỂM THỬ (MAIN DRIVER)
# =============================================================================
if __name__ == "__main__":
    print("=" * 65)
    print("     CHƯƠNG TRÌNH PHÂN TÍCH NHẬT KÝ MÁY CHỦ (PROCEDURAL PYTHON)")
    print("=" * 65)

    # 1. Đọc và lọc tệp log
    logs = parse_logs("server_logs.txt")
    print(f"✅ Đã đọc thành công {len(logs)} bản ghi hợp lệ từ 'server_logs.txt'.")

    # 2. Phân tích lưu lượng & truy vết Blacklist
    blacklist = {"10.0.0.99", "172.16.0.5", "198.51.100.2"}
    traffic_by_ip, error_by_ip, suspicious_ips = analyze_traffic(logs, blacklist)
    
    print(f"\n✅ Đã phát hiện {len(suspicious_ips)} IP độc hại vi phạm Blacklist:")
    for s in suspicious_ips:
        print(f"   ⚠️ Địa chỉ: {s} (Ghi nhận {error_by_ip.get(s, 0)} lần lỗi HTTP)")

    # 3. Sắp xếp bằng Insertion Sort theo lưu lượng giảm dần
    traffic_list = list(traffic_by_ip.items())
    sorted_traffic = insertion_sort_traffic(traffic_list)
    
    print("\n--- Bảng xếp hạng lưu lượng truyền tải (Xếp bằng Insertion Sort) ---")
    for rank, (ip, b) in enumerate(sorted_traffic, start=1):
        print(f"  #{rank} {ip:<18} : {b:>8,d} Bytes | Lỗi: {error_by_ip.get(ip, 0)}")

    # 4. Tìm kiếm nhị phân đệ quy
    all_unique_ips = sorted(list(traffic_by_ip.keys()))
    target = "10.0.0.99"
    idx = recursive_binary_search_ip(all_unique_ips, 0, len(all_unique_ips) - 1, target)
    if idx != -1:
        print(f"\n✅ Tìm thấy IP '{target}' tại vị trí index {idx} trong danh mục sắp xếp.")
    else:
        print(f"\n❌ Không tìm thấy IP '{target}'!")

    # 5. Xuất báo cáo an ninh mạng
    report_file = "security_report.txt"
    export_security_report(report_file, len(logs), sorted_traffic, error_by_ip, suspicious_ips)
    print(f"\n✅ Đã xuất báo cáo hoàn chỉnh ra file '{report_file}'.")
    print("=" * 65)
