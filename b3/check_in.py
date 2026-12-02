
"""
Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list:[mã đặt chỗ, họ tên, hành lý ký gửi (kg)].Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]

BAGGAGE_LIMIT = 20


def make_passengers():
    """Trả về bản sao danh sách hành khách mẫu."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Định dạng thông tin hành khách."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Chuẩn hóa và kiểm tra mã đặt chỗ."""

    code = text.strip().upper()

    # Mã phải có đúng 5 ký tự
    if len(code) != 5:
        raise ValueError(
            "Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số"
        )

    # Hai ký tự đầu phải là chữ cái
    if not code[0:2].isalpha():
        raise ValueError(
            "Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số"
        )

    # Ba ký tự cuối phải là chữ số
    if not code[2:5].isdigit():
        raise ValueError(
            "Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số"
        )

    return code


def parse_count(text):
    """Chuyển chuỗi thành số nguyên dương."""

    text = text.strip()

    if not text.isdigit() or int(text) == 0:
        raise ValueError(
            "Số hành khách phải là số nguyên dương"
        )

    return int(text)


def first_k(passengers, k):
    """Lấy k hành khách đầu tiên."""

    result = []

    for i in range(len(passengers)):
        if i >= k:
            break

        result.append(passengers[i][:])

    return result


def last_k(passengers, k):
    """Lấy k hành khách cuối cùng, giữ thứ tự."""

    result = []

    start = len(passengers) - k

    if start < 0:
        start = 0

    for i in range(start, len(passengers)):
        result.append(passengers[i][:])

    return result


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu đến cuối."""

    code = normalize_code(code)
    comparisons = 0

    for passenger in passengers:
        comparisons += 1

        if passenger[0] == code:
            return passenger, comparisons

    return None, comparisons


def find_early_stop(passengers, code):
    """Tìm kiếm có dừng sớm trên danh sách đã sắp xếp."""

    code = normalize_code(code)
    comparisons = 0

    for passenger in passengers:
        comparisons += 1

        if passenger[0] == code:
            return passenger, comparisons

        # Mã hiện tại lớn hơn mã cần tìm
        # nên không cần tìm tiếp
        if passenger[0] > code:
            return None, comparisons

    return None, comparisons


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí theo mã."""

    # Kiểm tra và chuẩn hóa mã
    code = normalize_code(code_text)

    # Kiểm tra mã đã tồn tại
    for passenger in passengers:
        if passenger[0] == code:
            raise ValueError(
                f"Mã đặt chỗ {code} đã check-in"
            )

    # Kiểm tra họ tên
    name = name.strip()

    if name == "":
        raise ValueError("Họ tên không được để trống")

    # Kiểm tra hành lý
    kg_text = kg_text.strip()

    if not kg_text.isdigit():
        raise ValueError(
            "Hành lý phải là số nguyên từ 0 đến 40 kg"
        )

    kg = int(kg_text)

    if kg < 0 or kg > 40:
        raise ValueError(
            "Hành lý phải là số nguyên từ 0 đến 40 kg"
        )

    # Tìm vị trí chèn để giữ thứ tự tăng dần
    position = 0

    while position < len(passengers):
        if passengers[position][0] > code:
            break

        position += 1

    # Tạo hành khách mới
    new_passenger = [code, name, kg]

    # Chèn vào đúng vị trí
    passengers.insert(position, new_passenger)

    # Trả về vị trí tính từ 1
    return position + 1


def baggage_stats(passengers):
    """Tính tổng kg và số người vượt giới hạn, không tạo list phụ."""

    total_kg = 0
    over_limit = 0

    for passenger in passengers:
        total_kg += passenger[2]

        if passenger[2] > BAGGAGE_LIMIT:
            over_limit += 1

    return total_kg, over_limit
