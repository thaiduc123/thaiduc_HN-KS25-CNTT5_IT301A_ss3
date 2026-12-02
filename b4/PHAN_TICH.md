# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) Xem theo thứ tự | 1| In danh sách| Danh sách rỗng|
| 1 (2 cách xem) Xếp hạng doanh số| 2| In danh sách| Danh sách rỗng|
| 2 (2 thao tác) Cộng doanh số |Mã(str) | Cộng doanh số vào nhân viên| Lỗi: Không có nhân viên |
| 2 (2 thao tác) Xoá |Mã(str) | Xóa nhân viên| Lỗi: Không có nhân viên |
| 3 Cao nhất và thấp nhất| không nhập| in ra dữ liệu| Chưa có nhân viên nào|
| 4 (2 thống kê) Đếm nhân viên đạt KPI| Ngưỡng(int)| Đếm nhân viên| Báo lỗi|
| 4 (2 thống kê) Doanh số trung bình | Không cần | In doanh số trung bình| Chưa có nhân viên nào|
| Menu chính, menu phụ | Lựa chọn từ 1 đến 5| gọi chức năng|báo lỗi |

## 2. Luồng chương trình
In hai dòng kết quả.

Chức năng 4 - Thống kê

Kiểm tra bảng có rỗng không.

Nếu rỗng, in Chưa có nhân viên nào..

Nếu có dữ liệu, hiển thị menu phụ:

Chọn 1: nhập ngưỡng KPI, kiểm tra số nguyên dương, đếm nhân viên có doanh số >= ngưỡng.

Chọn 2: tính tổng doanh số chia cho số nhân viên, định dạng một chữ số thập phân và đổi dấu chấm thành dấu phẩy.

Nếu nhập dữ liệu sai, in thông báo lỗi.

Nếu chọn sai menu phụ, in Lựa chọn không hợp lệ..

Luồng chương trình chính

Gọi make_staff() để tạo bản sao danh sách 5 nhân viên mẫu.

Hiển thị menu chính.

Nhận lựa chọn từ người dùng.

Gọi chức năng tương ứng từ 1 đến 4.

Sau khi thực hiện xong, quay lại menu chính.

Nếu chọn 5, in Đã chốt bảng doanh số. Tạm biệt! và kết thúc chương trình.
## 3. Xếp hạng: sort() hay sorted()
sort():
Thứ tự bảng gốc bị thay đổi
Thường cần O(n) bộ nhớ tạm trong quá trình sắp xếp của Python

Sorted():
Thứ tự bảng gốc giữ nguyên
O(n) để tạo danh sách kết quả mới, ngoài ra thuật toán sắp xếp cũng có bộ nhớ tạm

Chọn sorted() vì yêu cầu xếp hạng không được làm thay đổi thứ tự của bảng nhân viên ban đầu.
## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n)| O(1)|
| Sắp xếp rồi lấy đầu, cuối | O(n log n)| O(n)|

Một lượt duyệt chỉ cần O(n) thời gian và O(1) bộ nhớ phụ.

Sắp xếp rồi lấy đầu, cuối phải sắp xếp toàn bộ danh sách, mất O(n log n) thời gian và cần bộ nhớ phụ để tạo danh sách mới.
