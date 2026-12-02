
"""
Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng
cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list:
[mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Định dạng thông tin nhân viên."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Đổi chuỗi thành số nguyên dương."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Tìm nhân viên theo mã, không phân biệt hoa thường."""
    code = code.strip().upper()

    for s in staff:
        if s[0].upper() == code:
            return s

    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên."""
    code = code.strip().upper()

    employee = find_staff(staff, code)

    if employee is None:
        raise ValueError(f"Không có nhân viên {code}")

    amount = parse_positive(
        amount_text,
        "Doanh số phải là số nguyên dương"
    )

    employee[2] += amount

    return employee


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc."""
    code = code.strip().upper()

    employee = find_staff(staff, code)

    if employee is None:
        raise ValueError(f"Không có nhân viên {code}")

    staff.remove(employee)

    return employee


def ranking(staff):
    """Xếp doanh số giảm dần, giữ thứ tự nếu doanh số bằng nhau."""
    result = staff[:]

    # Bubble Sort giảm dần, sắp xếp ổn định
    for i in range(len(result) - 1):
        for j in range(len(result) - 1 - i):
            if result[j][2] < result[j + 1][2]:
                temp = result[j]
                result[j] = result[j + 1]
                result[j + 1] = temp

    return result


def best_and_worst(staff):
    """Tìm nhân viên cao nhất và thấp nhất trong một lượt duyệt."""
    if len(staff) == 0:
        return None, None

    best = staff[0]
    worst = staff[0]

    for i in range(1, len(staff)):
        if staff[i][2] > best[2]:
            best = staff[i]

        if staff[i][2] < worst[2]:
            worst = staff[i]

    return best, worst


def count_kpi(staff, threshold_text):
    """Đếm nhân viên có doanh số lớn hơn hoặc bằng ngưỡng KPI."""
    threshold = parse_positive(
        threshold_text,
        "Ngưỡng KPI phải là số nguyên dương"
    )

    count = 0

    for s in staff:
        if s[2] >= threshold:
            count += 1

    return count


def average_sales(staff):
    """Tính doanh số trung bình."""
    if len(staff) == 0:
        return None

    total = 0

    for s in staff:
        total += s[2]

    return total / len(staff)
