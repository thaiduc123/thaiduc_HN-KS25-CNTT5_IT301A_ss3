
"""
Chương trình menu dòng lệnh cho bưu cục GHTK.
Chạy: python main.py
"""

from don_hang import (make_orders,money,format_order,total_cod,find_order,add_order,count_by_district)

def show_menu():
    """In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")

def show_orders(orders):
    """Chức năng 1: Xem danh sách đơn."""

    if len(orders) == 0:
        print("Danh sách đơn đang trống.")
        return

    for i in range(len(orders)):
        print(f"{i + 1}. {format_order(orders[i])}")

    count, total = total_cod(orders)

    print(f"Tổng: {count} đơn, thu hộ {money(total)}")


def add_menu(orders):
    """Chức năng 2: Thêm đơn mới."""
    code = input("Nhập mã đơn: ")
    name = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")
    new_order = add_order(orders,code,name,district,cod_text)
    print(f"Đã thêm đơn {new_order[0]}. "f"Hiện có {len(orders)} đơn.")
    
def find_menu(orders):
    """Chức năng 3: Tra cứu đơn theo mã."""

    code = input("Nhập mã đơn: ")

    order, comparisons = find_order(orders, code)

    if order is not None:
        print(
            f"Tìm thấy: {format_order(order)} "
            f"(đã so sánh {comparisons} mã)."
        )
    else:
        code = code.strip().upper()

        print(
            f"Không tìm thấy đơn {code} "
            f"(đã so sánh {comparisons} mã)."
        )


def district_menu(orders):
    """Chức năng 4: Đếm đơn theo quận."""

    district = input("Nhập tên quận: ")

    if district.strip() == "":
        print("Lỗi: Quận không được để trống")
        return

    count = count_by_district(orders, district)

    print(f"Quận {district.strip()} có {count} đơn.")


def main():
    """Vòng lặp menu chính."""

    orders = make_orders()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_orders(orders)

        elif choice == "2":
            add_menu(orders)

        elif choice == "3":
            find_menu(orders)

        elif choice == "4":
            district_menu(orders)

        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
