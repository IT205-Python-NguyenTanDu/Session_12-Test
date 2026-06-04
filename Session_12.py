employees = ["id", "name", "salary"]
title_menu = "QUẢN LÍ NHÂN SỰ - STAFF MANAGER"
menu = (
    "1. Thêm nhân viên mới",
    "2. Danh sách nhân viên",
    "3. Xóa nhân viên khỏi hệ thống",
    "4. Thoát chương trình"
)
auto_id = 1
while True:
    print("="*(len(title_menu)+4))
    print(f":^{title_menu}")
    print("=" * (len(title_menu) + 4))
    for i in menu:
        print(f"{i}")
        print("=" * (len(title_menu) + 4))

    choice = input("Nhập lựa chọn của bạn: ").strip()
    if choice == "":
        print("Không được để trống!")
    if choice.isdigit():
        print("Vui lòng nhập số trong phạm vi (1-4)!")
    match choice:
        case "1":
            new_employee = input("Nhập tên nhân viên: ").strip()
            while True:
                if new_employee == "":
                    print("Tên nhân viên không được bỏ trống!")
                    new_employee = input("Nhập tên nhân viên: ").strip()
                else:
                    break
            employees["id"] = auto_id
            auto_id += 1
            employees["name"] = new_employee

            new_salary = input("Nhập lương của nhân viên: ").strip()
            while True:
                if new_salary == "":
                    print("Lương nhân viên không được bỏ trống!")
                    new_salary = input("Nhập lương của nhân viên: ").strip()
                else:
                    break
            employees["salary"] = new_salary
            print(f"Thêm thành công nhân viên {new_employee}")

        case "2":
            if len(employees) == 0:
                print("Chưa có nhân viên nào trong danh sách!")
            else:
                print(f"ID: {employees["id"]}")
                print(f"Name: {employees["name"]}")
                print(f"Salary: {employees["Salary"]}")
        case "3":
            delete_id = input("Nhập mã nhân viên cần xóa: ").strip()
            while True:
                if delete_id == "":
                    print("Mã nhân viên cần xóa không được bỏ trống!")
                    delete_id = input("Nhập mã nhân viên cần xóa: ").strip()
                else:
                    break
            for emp in employees:
                if emp["id"] == delete_id:
                    employees.remove(delete_id)
                    break
            else:
                print(f"Không tìm thấy mã nhân viên {delete_id} trong danh sách")
        case "4":
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")
            break