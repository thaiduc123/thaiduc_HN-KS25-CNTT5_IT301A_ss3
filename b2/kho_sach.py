
"""
Nghiệp vụ kho sách của nhà sách Fahasa chi nhánh Nguyễn Huệ.

Mỗi đầu sách là một list:[mã sách, tên sách, số cuốn tồn, giá bán].
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Trả về bản sao kho sách mẫu."""
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    """Định dạng tiền."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    """Định dạng thông tin sách."""
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def parse_positive(text, message):
    """Chuyển chuỗi thành số nguyên dương."""
    text = text.strip()

    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)

    return int(text)


def stock_summary(books):
    """Tính số đầu sách, tổng số cuốn và tổng giá trị tồn."""

    book_count = 0
    total_quantity = 0
    total_value = 0

    for book in books:
        book_count += 1
        total_quantity += book[2]
        total_value += book[2] * book[3]

    return book_count, total_quantity, total_value


def find_book(books, code):
    """Tìm sách theo mã, không phân biệt hoa thường."""

    code = code.strip().upper()

    for book in books:
        if book[0].upper() == code:
            return book

    return None


def add_stock(book, qty_text):
    """Cộng thêm số lượng vào sách đã có."""

    quantity = parse_positive(
        qty_text,
        "Số lượng phải là số nguyên dương"
    )

    book[2] += quantity

    return book[2]


def add_book(books, code, title, price_text, qty_text):
    """Thêm đầu sách mới vào kho."""

    # Chuẩn hóa dữ liệu
    code = code.strip().upper()
    title = title.strip()

    # Kiểm tra mã sách
    if code == "":
        raise ValueError("Mã sách không được để trống")

    if find_book(books, code) is not None:
        raise ValueError(f"Mã sách {code} đã có trong kho")

    # Kiểm tra tên sách
    if title == "":
        raise ValueError("Tên sách không được để trống")

    # Kiểm tra giá bán
    price = parse_positive(
        price_text,
        "Giá bán phải là số nguyên dương"
    )

    # Kiểm tra số lượng
    quantity = parse_positive(
        qty_text,
        "Số lượng phải là số nguyên dương"
    )

    # Tạo sách mới và thêm vào cuối kho
    new_book = [code, title, quantity, price]

    books.append(new_book)

    return new_book


def sell_book(books, code, qty_text):
    """Bán sách và cập nhật số lượng tồn."""

    code = code.strip().upper()

    # Kiểm tra mã sách
    book = find_book(books, code)

    if book is None:
        raise ValueError(f"Mã sách {code} không có trong kho")

    # Kiểm tra số lượng bán
    quantity = parse_positive(
        qty_text,
        "Số lượng phải là số nguyên dương"
    )

    # Kiểm tra tồn kho
    if quantity > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")

    # Trừ số lượng tồn
    book[2] -= quantity

    return book


def top_stock(books, k):
    """Lấy k sách tồn nhiều nhất, giữ thứ tự nếu tồn bằng nhau."""

    # Tạo danh sách bản sao, không thay đổi kho gốc
    result = [book[:] for book in books]

    # Sắp xếp giảm dần theo số lượng tồn
    # Chỉ đổi chỗ khi sách phía trước có tồn ít hơn
    for i in range(len(result)):
        for j in range(i + 1, len(result)):
            if result[i][2] < result[j][2]:
                temp = result[i]
                result[i] = result[j]
                result[j] = temp

    # Lấy tối đa k sách đầu tiên
    return result[:k]
