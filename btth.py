
staff_number = int(input("nhập số lượng nhân viên: "))

for i in range(staff_number):
    name_employee = input("nhập tên nhân viên: ")
    do_work_num_day = int(input("nhập số ngày làm: "))

    if do_work_num_day > 22 or do_work_num_day < 0:
        print("Dữ liệu không hợp lệ")

        continue

    print(f"{name_employee}: ", end = "")

    for j in range(do_work_num_day):
        print("*", end = "")

    print()

    if do_work_num_day == 0:
        print("nhân viên nghỉ toàn bộ tháng")
    elif do_work_num_day >= 18:
        print("Làm việc chăm chỉ")
    elif do_work_num_day < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")