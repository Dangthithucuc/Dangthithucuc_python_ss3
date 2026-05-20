print("---PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG---")
total_budget =  0
#Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1,4):
   print("Đang xử lý nhân viên số",employee_number)
   salary = int(input("Nhập mức lương (VNĐ): "))
   total_budget += salary
print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: ",total_budget,"VNĐ")
#sai vì cho cái total_budget = 0 trg vòng lặp vì mỗi lần chạy nó lại về 0

   