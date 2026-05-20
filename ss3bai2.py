print("---HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")
for employee_number in range(1,4):
    print("--- Đang xử lý nhân viên số",employee_number,"---")
    working_days = int(input("Nhập số ngày công trong tháng: "))
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thường.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đã gửi Email: Chúc mừng nhận được",bonus_amount, "VNĐ tiền thưởng!")
        print("-------------------------------------\n")
print("Đã hoàn tất q2uas trình duyệt thường cho 3 nhân viên!")
#nó vẫn chạy thống báo tính thưởng vì mình đang tách riêng câu lệnh ra giờ mình thêm cái else là đc