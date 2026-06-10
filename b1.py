raw_logs = []
processed_logs = []

def clean_data():
    global raw_logs
    raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    translator = str.maketrans("", "", "!@#$")
    cleaned_input = raw_input.translate(translator)
    raw_logs = [log.strip() for log in cleaned_input.split(';') if log.strip()]
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_logs():
    global processed_logs
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return

    processed_logs = [log for log in raw_logs if "error" in log.lower() or "critical" in log.lower()]
    
    if processed_logs:
        print("Tìm thấy cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")
    else:
        print("Không có log cảnh báo nào.")

def mask_ip():
    if not processed_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return

    print("--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    
    masked_results = []
    for log in processed_logs:
        words = log.split()
        new_words = []
        for word in words:
            if "." in word and all(part.isdigit() for part in word.split('.') if part.isdigit()):
                parts = word.split('.')
                if len(parts) == 4:
                    masked_ip = f"{parts[0]}.{parts[1]}.*.*"
                    new_words.append(masked_ip)
                else:
                    new_words.append(word)
            else:
                new_words.append(word)
        masked_results.append(" ".join(new_words))
    
    for i, log in enumerate(masked_results, 1):
        print(f"{i}. {log}")
    return masked_results

def main():
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                clean_data()
            case "2":
                filter_logs()
            case "3":
                mask_ip()
            case "4":
                print("Đang đóng hệ thống. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()