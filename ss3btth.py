n = input("Nhập số lượng nhân viên: ")
for i in range(1,n):
    employee_name = input("Tên nhân viên: ")
    working_days = int(input("Số ngày đi làm: "))
    print("Thông tin nhân viên: ")
    print(f"tên: {employee_name}")
    print(f'Số ngày đi làm: {working_days}')
    if working_days < 20:
        print("Cần cải thiện chuyên cần")
    else:
        print("Nhân viên chuyên cần tốt")
    
