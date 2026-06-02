staff_list = []

check = True

while check:
    menu = """
        QUẢN LÝ NHÂN SỰ - STAFF MANAGER
    1. Thêm nhân viên mới
    2. Danh sach nhân viên
    3. Tìm kiem nhan viên (theo mã)
    4. Xóa nhân viên khỏi hệ thông
    5. Thoát chương trình
    """
    print(menu)

    choice = input("Nhập lựa chọn (1-5): ").strip()
    if choice == "":
        print("Lựa chọn không được để trống!")
        continue

    choice_int = int(choice)


    match choice_int:
        case 1:
            if not staff_list:
                new_staff_id = 101
            else:
                new_staff_id = staff_list[-1]['id'] + 1

            new_staff_name = input("Nhập tên nhân viên: ").strip().title()
            if new_staff_name == "":
                print("Tên nhân viên không được bỏ trống!")
                continue


            new_staff_income = input("Nhập mức lương của nhân viên: ").strip()
            if new_staff_income == "":
                print("Lương nhân viên không được bỏ trống! , yêu cầu nhập lại")
                continue
                
            if not new_staff_income.isdigit() or float(new_staff_income) <= 0:
                print("Lương của nhân viên không hợp lệ , vui lòng nhập lại")
                continue

            new_staff_income_float = float(new_staff_income)


            new_staff = {
                "id": new_staff_id,
                "name": new_staff_name,
                "income": new_staff_income_float
            }
            
            staff_list.append(new_staff)
            print(f"Đã thêm thành công nhân viên {new_staff_id}")

            print()
        case 2:
            if not staff_list:
                print("Chưa có dữ liệu nhân sự!")
                continue

            print(f"{"ID":<8} | {"TÊN NHÂN VIÊN":<18} | {"MỨC LƯƠNG":<6}")
            for staff in staff_list:
                print(f"{staff['id']:<8} | {staff['name']:<18} | {staff['income']:<6}")
            print()
        case 3:
            search_staff_id = input("Nhập ID cần tìm kiếm: ").strip()
            if search_staff_id == "":
                print("ID không được để trống!")
                if not search_staff_id.isdigit():
                    print("Mã nhân viên phải là một số!")
                    continue

            search_staff_id_int = int(search_staff_id)
            find = False

            for staff in staff_list:
                if staff['id'] == search_staff_id_int:
                    find = True
                    print(f"{staff['id']:<8} | {staff['name']:<18} | {staff['income']:<6}")
                    break
            
            if find == False:
                print("Không tìm thấy nhân viên có ID này!")
            print()
        case 4:
            delete_staff_id = input("Nhập mã id nhân viên cần xóa: ").strip()
            if delete_staff_id == "":
                print("Mã nhân viên không được để trống!")
                continue
            
            if not delete_staff_id.isdigit():
                print("Mã nhân viên phải là số")
                continue

            delete_staff_id_int = int(delete_staff_id)

            find = False

            for index , staff in enumerate(staff_list):
                if staff['id'] == delete_staff_id_int:
                    find = True
                    remove_id = staff_list.pop(index)
                    print(f"Đã xóa thành công nhân viên {remove_id['id']} ra khỏi danh sách")
                    break

            if find == False:
                print("Không tìm thấy nhân viên để xóa!")
            print()
        case 5:
            check = False
            print("Đã thoát chương trình!")
        case _:
            print("Không có lựa chọn hợp lệ!")
