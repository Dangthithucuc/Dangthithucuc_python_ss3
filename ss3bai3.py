for i in range(1,4):
    print("--- Đang xử lý nhân viên số",i,"---")
    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ và tên nhân viên: ")
    department = input("Nhập phòng ban công tác")
    
    if employee_id.strip() == "" or employee_name.strip() == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
    else:
        print(f"Mã nhân viên: {employee_id}"f"Tên nhân viên: {employee_name}"f"Phòng ban công tác: {department}")
    
# có sẵn 3 sinh viên rồi nên là dùng vòng lặp for
# còn kiểm tra dữ liệu thì dùng if