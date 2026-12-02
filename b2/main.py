
"""
Chương trình menu dòng lệnh cho kho sách Fahasa.Chạy: python main.py
"""

from kho_sach import (make_books,money,format_book,stock_summary,find_book,add_stock,add_book,sell_book,top_stock)

def show_menu():
    """In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")

def show_books(books):
    """Chức năng 1: Xem kho sách."""

    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    # In từng đầu sách
    for i in range(len(books)):
        print(f"{i + 1}. {format_book(books[i])}")

    # Tính tổng kho
    book_count, total_quantity, total_value = stock_summary(books)

    print(
        f"Tổng: {book_count} đầu sách, "
        f"{total_quantity} cuốn, "
        f"trị giá {money(total_value)}"
    )


def receive_menu(books):
    """Chức năng 2: Nhập sách."""

    code = input("Mã sách: ")

    # Kiểm tra sách đã có trong kho chưa
    book = find_book(books, code)

    if book is not None:
        print(f"Mã đã có: {book[1]} (tồn {book[2]}).")

        qty_text = input("Số lượng nhập thêm: ")

        try:
            new_quantity = add_stock(book, qty_text)

            print(f"Đã cộng thêm sách. Tồn mới: {new_quantity}.")

        except ValueError as error:
            print(f"Lỗi: {error}")

    else:
        # Nếu là sách mới thì nhập đầy đủ thông tin
        title = input("Tên sách: ")
        price_text = input("Giá bán (đồng): ")
        qty_text = input("Số lượng nhập: ")

        try:
            new_book = add_book(
                books,
                code,
                title,
                price_text,
                qty_text
            )

            print(
                f"Đã thêm sách mới {new_book[0]}. "
                f"Kho có {len(books)} đầu sách."
            )

        except ValueError as error:
            print(f"Lỗi: {error}")


def sell_menu(books):
    """Chức năng 3: Bán sách."""

    code = input("Mã sách: ")
    qty_text = input("Số lượng bán: ")

    try:
        book = sell_book(books, code, qty_text)

        print(f"Đã bán sách. Số cuốn còn lại: {book[2]}.")

    except ValueError as error:
        print(f"Lỗi: {error}")

def sell_menu(books):
    """Chức năng 3: Bán sách."""

    code = input("Mã sách: ")
    qty_text = input("Số lượng bán: ")
    book = sell_book(books, code, qty_text)
    print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")

    
def top_menu(books):
    """Chức năng 4: Top 3 sách tồn nhiều nhất."""

    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    print("Top 3 sách tồn nhiều nhất:")

    # Lấy danh sách top 3
    result = top_stock(books, 3)

    for i in range(len(result)):
        print(f"{i + 1}. {format_book(result[i])}")


def main():
    """Vòng lặp menu chính."""

    books = make_books()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_books(books)

        elif choice == "2":
            receive_menu(books)

        elif choice == "3":
            sell_menu(books)

        elif choice == "4":
            top_menu(books)

        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
