choice = 1
name = ""
while choice !=3:
    print("----MENU----")
    print("1.Nhập tên")
    print("2.Xóa tên")
    print("3.Thoát")
    choice = int(input("Nhập lựa chọn: "))
    match choice:
        case 1:
            name = input("Nhập tên: ")
            print(f"Xin chào {name}")
        case 2:
            print(f"tạm biệt: {name}")
            name = ""
        case 3:
            print("Thoát chương trình")
        case _:
            print("lựa chọn không hợp lệ")
   
    
   