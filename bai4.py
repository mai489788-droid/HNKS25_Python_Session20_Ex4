import logging

logging.basicConfig(
    filename='roster_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def calculate_actual_pay(player_dict):
    base_salary = player_dict['salary']
    current_status = player_dict.get('status', 'Unknown')
    
    if current_status == 'Benched':
        return base_salary * 0.5
    else:
        return base_salary

def display_roster(roster_list):
    logging.info("Coach viewed the team roster.")
    
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái':<10}")
    print("-" * 80)
    
    for player in roster_list:
        current_status = player.get('status', 'Unknown')
        
        if current_status == "Benched":
            display_name = player['name'] + " [DỰ BỊ]"
        else:
            display_name = player['name']
            
        salary_val = player.get('salary', 0.0)
        
        print(f"{player['player_id']:<8} | {display_name:<20} | {player['role']:<15} | {salary_val:<12,.1f} | {current_status:<10}")

def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    input_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    for player in roster_list:
        if player['player_id'] == input_id:
            logging.warning(f"Failed to sign player - Duplicate player ID {input_id}")
            print(f"\nLỗi: Mã tuyển thủ {input_id} đã tồn tại.")
            return

    input_name = input("Nhập tên tuyển thủ: ").strip()
    input_role = input("Nhập vị trí thi đấu: ").strip()

    while True:
        try:
            input_salary = float(input("Nhập mức lương hàng tháng: "))
            if input_salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            
            break
        except ValueError:
            logging.warning("Failed to sign player - Invalid salary input")
            print("\nLương phải là số. Vui lòng nhập lại.")

    new_player = {
        "player_id": input_id,
        "name": input_name,
        "role": input_role,
        "salary": input_salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    
    logging.info(f"Signed new player {input_name} with salary {input_salary}")
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {input_name}.")

def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    update_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()

    player_obj = None
    for player in roster_list:
        if player['player_id'] == update_id:
            player_obj = player
            break
    
    if player_obj is None:
        logging.warning(f"Failed to update player - Player ID {update_id} not found")
        print(f"\nKhông tìm thấy tuyển thủ mang mã {update_id}.")
        return

    print(f"\nTuyển thủ: {player_obj['name']}")
    print(f"Vị trí: {player_obj['role']}")
    print(f"Lương hiện tại: {player_obj['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {player_obj.get('status', 'Unknown')}")

    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    
    user_choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    if user_choice == '1':
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: "))
                if new_salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    continue
                
                old_salary = player_obj['salary']
                player_obj['salary'] = new_salary
                logging.info(f"Updated player {update_id} salary from {old_salary} to {new_salary}")
                print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {update_id}.")
                break
            except ValueError:
                print("Lương phải là số. Vui lòng nhập lại.")
                
    elif user_choice == '2':
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        new_status = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        
        if new_status == '1':
            player_obj['status'] = "Active"
            logging.info(f"Updated player {update_id} status to Active")
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {update_id}.")
        elif new_status == '2':
            player_obj['status'] = "Benched"
            logging.info(f"Updated player {update_id} status to Benched")
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {update_id}.")
        else:
            print("\nLựa chọn trạng thái không hợp lệ.")
    else:
        print("\nLựa chọn không hợp lệ.")

def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận':<15}")
    print("-" * 80)
    
    total_payroll = 0.0
    for player in roster_list:
        try:
            base_salary = player['salary'] 
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            
            current_status = player.get('status', 'Unknown')
            print(f"{player['player_id']:<8} | {player['name']:<15} | {current_status:<10} | {base_salary:<12,.1f} | {actual_pay:<15,.1f}")
        except KeyError as e:
            logging.error(f"Missing key while generating payroll report: {str(e)}")
            print("-" * 80)
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            print("-" * 80)
            break
            
    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total_payroll}")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_roster(roster)
        elif choice == '2':
            sign_player(roster)
        elif choice == '3':
            update_player_status(roster)
        elif choice == '4':
            generate_payroll_report(roster)
        elif choice == '5':
            logging.info("System shutdown.")
            print("Thoát hệ thống thành công. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")

if __name__ == "__main__":
    main()
# CÁCH LÀM (APPROACH) & PHƯƠNG PHÁP GIẢI QUYẾT:
# 1. Cấu trúc dữ liệu: Sử dụng List chứa các Dictionary (`roster`) để lưu trữ danh 
# sách tuyển thủ. Mỗi bản ghi (Dictionary) quản lý trọn vẹn thông tin của 1 người.
# 2. Xử lý ngoại lệ (Exception Handling): 
# - Dùng `try...except ValueError` khi ép kiểu float() cho tiền lương để bẫy 
# lỗi hệ thống bị sập khi HLV lỡ tay gõ nhầm chữ.
#   - Dùng vòng lặp `while True` để liên tục yêu cầu nhập lại nếu dữ liệu nhập 
# (lương âm, sai kiểu) không hợp lệ.
#  - Dùng hàm `.get('status', 'Unknown')` hoặc bẫy `KeyError` ở Chức năng 4 
# để xử lý an toàn trường hợp dữ liệu bị khuyết key.
# 3. Clean Code: Tách logic từ 1 file script rườm rà thành các hàm độc lập có 
#  nhiệm vụ chuyên biệt (Single Responsibility Principle). 
# 4. Tự động hóa Logging: Sử dụng thư viện `logging` ghi đè vào file `roster_app.log`
#  giúp đội IT lưu vết mọi hoạt động cập nhật hoặc lỗi xảy ra.
#
# LUỒNG CHẠY CỦA CHƯƠNG TRÌNH EXECUTION FLOW
#
# Bước 1 (Khởi tạo): File chạy, cấu hình hệ thống Logging và tải dữ liệu 
# `roster` mặc định vào bộ nhớ.
# Bước 2 (Vòng lặp Menu): Hàm `main()` kích hoạt vòng lặp vô hạn `while True`,
#  in ra Menu gồm 5 chức năng và chờ người dùng nhập số (1-5).
# Bước 3 (Điều hướng): Hệ thống dùng câu lệnh `if/elif` để rẽ nhánh chức năng:
#  Chọn 1: Gọi hàm `display_roster()`, quét mảng và in bảng danh sách.
# Chọn 2: Gọi hàm `sign_player()`, kiểm tra ID không trùng, nhập thông tin, 
#  gán mặc định là Active và thêm vào List.
#  Chọn 3: Gọi hàm `update_player_status()`, định vị theo ID, hỏi HLV muốn 
# sửa Lương hay Trạng thái -> ghi đè dữ liệu mới.
# Chọn 4: Gọi hàm `generate_payroll_report()`, tính toán lại quỹ lương 
# thực nhận qua hàm phụ trợ `calculate_actual_pay()`.
# Bước 4 (Thoát): Nếu người dùng chọn 5, hệ thống ghi log "System shutdown", in lời 
#  chào tạm biệt và dùng lệnh `break` bẻ gãy vòng lặp, tắt hoàn toàn phần mềm.