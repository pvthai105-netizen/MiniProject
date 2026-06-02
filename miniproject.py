parking_list = []
id_index = 1
while True:
    choice = input("""|===== QUẢN LÝ BAI XE - SMART PARKING ===== |
==========================================
1. Thêm xe mới vào bãi
2. Hien thị danh sach xe trong bãi
3. Tìm kiêm xe theo mã (id)
4. Xóa xe khỏi bãi (khi xe ra)
5. Thoat chuong trinh
==========================================
Mời bạn chọn chức năng (1-5): """)
    match choice:
        case "1":
            while True:
                name_user = input("Vui lòng nhập tên chủ xe: ").strip().title()
                type_car = input("Vui lòng nhập loại xe: ").strip()
                if name_user == " " or type_car == " ":
                    print("Vui lòng nhập đầy đủ thông tin")
                    continue
                new_list = {"id": id_index,
                            "type_car":type_car,
                            "name_user": name_user,
                            }
                parking_list.append(new_list)
                print("Đã thêm thành công")
                id_index += 1
                break
        case "2":
            if parking_list == []:
                print("Bãi đỗ xe hiện đang trống")
                break
            print(f"ID | {'Loại xe':<10} | {'Chủ xe':<15}")
            print("-"*60)
            for car in parking_list:
                print(f"{car['id']} | {car['type_car']:<10} | {car['name_user']:<15}")
        case "3":
            while True:
                id_input = input("Nhập ID xe cần tìm: ").strip()
                if not id_input.isdigit():
                    print("ID không được chưa ký tự chữ")
                    continue
                id_input = int(id_input)
                if id_input <= 0:
                    print("Vui lòng nhập id hợp lệ") 
                    continue
                found = False
                for car in parking_list:
                    if car['id'] == id_input:
                        found = True
                        break
                if not found:
                    print(f"Không tìm thấy xe có ID {id_input}")
                    continue
                print(f"Thông tin xe: {car}")
                break
        case "4":
            while True:
                id_input = input("Nhập ID xe cần xóa: ").strip()
                if not id_input.isdigit():
                    print("ID không được chưa ký tự chữ")
                    continue
                id_input = int(id_input)
                if id_input <= 0:
                    print("Vui lòng nhập id hợp lệ") 
                    continue
                found = False
                for car in parking_list:
                    if car['id'] == id_input:
                        found = True
                        break
                if not found:
                    print("Không tìm thấy xe để xóa!")
                    continue
                parking_list.remove(car)
                print(f"Đã xóa xe ID {id_input} thành công !")
                break
        case "5":
            print("Đã thoát chương trình")
            break
        case _:
            print("Không có lựa chọn này!")
                
        


