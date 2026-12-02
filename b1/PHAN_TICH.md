# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách| list| In từng đơn| Danh sách đơn đang trống|
| 2. Thêm đơn| Mã (str), người nhận (str), quận (str), tiền thu (str)| Thêm đơn vào cuối danh sách| Thông báo lỗi|
| 3. Tra cứu đơn| Mã (str)| in thông tin đơn| Không tìm thấy đơn|
| 4. Đếm đơn| quận (str)| in số đơn trong quận | thông báo lỗi|
| Menu. Lựa chọn | str| nhập lựa chọn| Lựa chọn không hợp lệ|

## 2. Luồng chương trình
1. Khởi tạo danh sách đơn bằng hàm make_orders.
2. Hiển thị menu 
3. Nhập lựa chọn 
4. Kiểm tra lựa chọn:
   - 1: gọi show_orders để xem danh sách và tổng tiền.
   - 2: gọi add_menu để nhập và thêm đơn mới.
   - 3: gọi find_menu để tra cứu đơn theo mã.
   - 4: gọi district_menu để đếm đơn theo quận.
   - 5: in thông báo thoát và kết thúc chương trình.
   - Trường hợp khác: in thông báo lựa chọn không hợp lệ.
5. Quay lại bước 2 nếu chưa thoát.
## 3. Số lần so sánh của tra cứu
Chức năng 3 sử dụng phương pháp tìm kiếm linear
Chương trình duyệt danh sách từ đầu đến cuối và dừng ngay khi tìm thấy mã đơn
Với 5 đơn mẫu:
| Trường hợp | 5 đơn mẫu | n đơn |
|---|---:|---:|
| Mã ở đầu (GH1001) | 1 lần | 1 lần |
| Mã ở cuối (GH1005) | 5 lần | n lần |
| Mã không có (GH9999) | 5 lần | n lần |

- Trường hợp tốt nhất: mã cần tìm nằm ở vị trí đầu tiên, chỉ cần 1 lần so sánh.
- Trường hợp xấu nhất: mã nằm ở cuối danh sách hoặc không tồn tại, cần n lần so sánh.
- Số lần so sánh phụ thuộc vào vị trí của mã cần tìm trong danh sách.
- Thuật toán không sử dụng sắp xếp trước hoặc cấu trúc dữ liệu bổ trợ.
## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách | O(n) | Duyệt toàn bộ danh sách để in từng đơn |
| 2. Thêm đơn | O(n) | Phải duyệt danh sách để kiểm tra mã |
| 3. Tra cứu đơn | O(n) | Tìm kiếm tuyến tính |
| 4. Đếm đơn  | O(n) | Phải duyệt toàn bộ danh sách để đếm số đơn |
