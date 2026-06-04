employees = []
title_menu = "QUẢN LÍ NHÂN SỰ - STAFF MANAGER"
menu = (
    "1. Thêm nhân viên mới",
    "2. Danh sách nhân viên",
    "3. Xóa nhân viên khỏi hệ thống",
    "4. Thoát chương trình"
)
auto_id = 101

while True:
    width = len(title_menu) + 4
    print("=" * width)
    print(f"{title_menu:^{width}}")
    print("=" * width)
    for i in menu:
        print(f"  {i}")
    print("=" * width)

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "":
        print("Không được để trống!")
        continue

    if not choice.isdigit():
        print("Vui lòng nhập số trong phạm vi (1-4)!")
        continue

    match choice:
        case "1":
            new_employee = input("Nhập tên nhân viên: ").strip()
            while True:
                if new_employee == "":
                    print("Tên nhân viên không được bỏ trống!")
                    new_employee = input("Nhập tên nhân viên: ").strip()
                else:
                    break

            while True:
                new_salary = input("Nhập lương của nhân viên: ").strip()
                if new_salary == "":
                    print("Lương nhân viên không được bỏ trống!")
                else:
                    try:
                        salary_value = float(new_salary)
                        if salary_value <= 0:
                            print("Lương phải là số dương (> 0)!")
                        else:
                            break
                    except ValueError:
                        print("Lương không hợp lệ, vui lòng nhập lại!")

            new_record = {"id": auto_id, "name": new_employee, "salary": salary_value}
            employees.append(new_record)
            print(f"Thêm thành công nhân viên {new_employee}! ID: {auto_id}")
            auto_id += 1

        case "2":
            if len(employees) == 0:
                print("Chưa có nhân viên nào trong danh sách!")
            else:
                print("-" * 45)
                print(f"{'ID':<8} {'Tên nhân viên':<20} {'Lương':>12}")
                print("-" * 45)
                for emp in employees:
                    print(f"{emp['id']:<8} {emp['name']:<20} {emp['salary']:>12,.0f}")
                print("-" * 45)

        case "3":
            delete_id = input("Nhập mã nhân viên cần xóa: ").strip()
            while True:
                if delete_id == "":
                    print("Mã nhân viên cần xóa không được bỏ trống!")
                    delete_id = input("Nhập mã nhân viên cần xóa: ").strip()
                else:
                    break

            found = False
            for emp in employees:
                if emp["id"] == int(delete_id):
                    employees.remove(emp)
                    print(f"Đã xóa nhân viên ID {delete_id} thành công!")
                    found = True
                    break
            if not found:
                print(f"Không tìm thấy mã nhân viên {delete_id} trong danh sách!")

        case "4":
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")