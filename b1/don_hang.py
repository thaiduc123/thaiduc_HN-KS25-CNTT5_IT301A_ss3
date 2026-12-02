
"""
Nghiệp vụ danh sách đơn giao trong ngày của bưu cục GHTK.

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Trả về bản sao danh sách đơn mẫu."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Định dạng tiền."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Định dạng thông tin một đơn."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về số đơn và tổng tiền thu hộ."""
    count = 0
    total = 0

    for order in orders:
        count += 1
        total += order[3]

    return count, total


def find_order(orders, code):
    """Tìm đơn theo mã, không phân biệt hoa thường."""
    code = code.strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1

        if order[0].upper() == code:
            return order, comparisons

    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    """Kiểm tra dữ liệu và thêm đơn mới."""

    # Chuẩn hóa dữ liệu
    code = code.strip().upper()
    name = name.strip()
    district = district.strip()
    cod_text = cod_text.strip()

    # Kiểm tra mã đơn
    if code == "":
        raise ValueError("Mã đơn không được để trống")

    for order in orders:
        if order[0].upper() == code:
            raise ValueError(f"Mã đơn {code} đã tồn tại")

    # Kiểm tra người nhận
    if name == "":
        raise ValueError("Người nhận không được để trống")

    # Kiểm tra quận
    if district == "":
        raise ValueError("Quận không được để trống")

    # Kiểm tra tiền thu hộ
    if cod_text == "" or not cod_text.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    cod = int(cod_text)

    # Tạo đơn mới
    new_order = [code, name, district, cod]

    orders.append(new_order)

    return new_order


def count_by_district(orders, district):
    """Đếm số đơn theo quận, không phân biệt hoa thường."""

    district = district.strip().lower()

    count = 0

    for order in orders:
        if order[2].strip().lower() == district:
            count += 1

    return count
