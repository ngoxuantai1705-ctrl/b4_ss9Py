'''
Phân tích Input / Output
Input

Người dùng nhập dữ liệu từ bàn phím:

Lựa chọn menu chính (1-4)
Lựa chọn menu cập nhật (1-4)
Mã đơn hàng (string)
Trạng thái đơn hàng (string)
Vị trí cần sửa/xóa (int)

Output

Chương trình hiển thị:

Danh sách đơn hàng
Thông báo thêm/sửa/xóa thành công
Thông báo lỗi nếu dữ liệu không hợp lệ
Thống kê số lượng đơn theo trạng thái
'''
'''
Khởi tạo danh sách order_list

Lặp vô hạn:
    Hiển thị menu chính
    Nhập lựa chọn

    Nếu chọn 1:
        Nếu danh sách rỗng:
            In thông báo rỗng
        Ngược lại:
            In toàn bộ đơn hàng

    Nếu chọn 2:
        Lặp menu cập nhật

            Nếu chọn 1:
                Nhập mã + trạng thái
                Chuẩn hóa dữ liệu
                Ghép chuỗi
                append vào list

            Nếu chọn 2:
                Nhập vị trí
                Kiểm tra hợp lệ

                Nếu hợp lệ:
                    Nhập dữ liệu mới
                    Cập nhật phần tử

                Ngược lại:
                    Báo lỗi

            Nếu chọn 3:
                Nhập vị trí
                Kiểm tra hợp lệ

                Nếu hợp lệ:
                    pop phần tử
                    In phần tử đã xóa

                Ngược lại:
                    Báo lỗi

            Nếu chọn 4:
                Quay lại menu chính

            Ngược lại:
                Báo lỗi

    Nếu chọn 3:
        Khởi tạo biến đếm
        Duyệt danh sách
        Tách trạng thái
        Tăng biến đếm
        In thống kê

    Nếu chọn 4:
        Thoát chương trình

    Ngược lại:
        Báo lỗi
'''


# Danh sách đơn hàng ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

# Chương trình chính
while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    main_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()


    if main_choice == "1":

        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")

            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")


    elif main_choice == "2":

        while True:

            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            sub_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()


            if sub_choice == "1":

                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                order_status = input("Nhập trạng thái đơn hàng: ").strip().upper()

                new_order = f"{order_code} - {order_status}"

                order_list.append(new_order)

                print("Đã thêm đơn hàng thành công!")


            elif sub_choice == "2":

                position = input("Nhập vị trí cần sửa: ").strip()

                # Kiểm tra nhập số
                if not position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                position = int(position)

                # Kiểm tra phạm vi hợp lệ
                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue

                # Chuyển về index
                index = position - 1

                new_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                new_status = input("Nhập trạng thái mới: ").strip().upper()

                updated_order = f"{new_code} - {new_status}"

                order_list[index] = updated_order

                print("Cập nhật đơn hàng thành công!")


            elif sub_choice == "3":

                position = input("Nhập vị trí cần xóa: ").strip()

                # Kiểm tra nhập số
                if not position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                position = int(position)

                # Kiểm tra vị trí hợp lệ
                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue

                index = position - 1

                deleted_order = order_list.pop(index)

                print(f"Đã xóa đơn hàng: {deleted_order}")

            # --------------------------
            # 2.4 QUAY LẠI
            # --------------------------
            elif sub_choice == "4":
                break

            # --------------------------
            # NHẬP SAI MENU CON
            # --------------------------
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")


    elif main_choice == "3":

        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0

        # Duyệt danh sách đơn hàng
        for order in order_list:

            # Tách trạng thái
            parts = order.split(" - ")

            status = parts[1]

            # Thống kê
            if status == "PENDING":
                pending_count += 1

            elif status == "DELIVERING":
                delivering_count += 1

            elif status == "COMPLETED":
                completed_count += 1

            elif status == "CANCELLED":
                cancelled_count += 1

        # Hiển thị kết quả
        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {pending_count}")
        print(f"DELIVERING: {delivering_count}")
        print(f"COMPLETED: {completed_count}")
        print(f"CANCELLED: {cancelled_count}")
        print(f"Tổng số đơn hàng: {len(order_list)}")


    elif main_choice == "4":

        print("Thoát chương trình.")
        break


    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

