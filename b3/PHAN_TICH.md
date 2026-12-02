# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) Xem toàn bộ| Không cần| In toàn bộ danh sách| không có hành khách|
| 1 (3 cách xem) Xem k người đầu| k(str)| In tối đa k hành khách| Lỗi |
| 1 (3 cách xem) Xem k người cuối|k(str) | In tối đa k hành khách| lỗi |
| 2 Check-in | Mã đặt chỗ, họ tên, hành lý| Thêm hành khách |Lỗi |
| 3 (2 cách tìm) Tìm tuần tự| Mã đặt chỗ| In thông tin | Lỗi|
| 3 (2 cách tìm)Tìm có dừng sớm | Mã đặt chỗ| In thông tin | Lỗi |
| 4 Thống kê| Không cần| In tổng hành lý| rỗng thì in tổng = 0 |
| Menu chính, menu phụ | số| thực hiện chức năng|  Lỗi|

## 2. Luồng chương trình
1 - Xem danh sách
chọn một trong ba cách:
    1: in toàn bộ danh sách.
    2: nhập k, kiểm tra k là số nguyên dương, lấy k hành khách đầu.
    3: nhập k, kiểm tra k là số nguyên dương, lấy k hành khách cuối.
In danh sách kết quả.

2 - Check-in
Nhập mã đặt chỗ, họ tên và số kg hành lý.
Chuẩn hóa mã: bỏ khoảng trắng và chuyển thành chữ in hoa.
Kiểm tra định dạng mã.
Kiểm tra mã đã tồn tại chưa.
Kiểm tra họ tên không rỗng.
Kiểm tra hành lý là số nguyên từ 0 đến 40.
    Nếu có lỗi, thông báo lỗi và không thay đổi danh sách.
    Nếu hợp lệ, tìm vị trí phù hợp theo thứ tự mã tăng dần.
Chèn hành khách vào danh sách và thông báo vị trí check-in.

3 - Tra cứu mã đặt chỗ
Hiển thị menu chọn cách tìm.
Nhập mã và chuẩn hóa mã.
Nếu chọn tìm tuần tự:
    Duyệt từ đầu đến cuối danh sách.
    Mỗi hành khách được xét tính là một lần so sánh.
    Dừng khi tìm thấy hoặc đã duyệt hết danh sách.
Nếu chọn tìm có dừng sớm:
    Duyệt danh sách đã được sắp xếp tăng dần theo mã.
        Nếu mã hiện tại bằng mã cần tìm thì trả về kết quả.
        Nếu mã hiện tại lớn hơn mã cần tìm thì dừng vì mã cần tìm không thể nằm phía sau.
        Nếu hết danh sách mà chưa tìm thấy thì thông báo không có mã.
In kết quả và số lần so sánh.

4 - Thống kê hành lý
Khởi tạo total_kg = 0 và over_limit = 0.
Duyệt từng hành khách:
Cộng số kg hành lý vào tổng.
    Nếu số kg lớn hơn 20 thì tăng biến đếm vượt mức.
    In tổng kg hành lý và số hành khách vượt 20 kg.

5 - kết thúc chương trình.
## 3. Số lần so sánh của hai cách tìm

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 |4 | 4|
| CA000 | 6| 2|
| AA000 | 6| 1|
| ZZ999 | 6| 6|

Nhận xét và Big-O:
Tìm tuần tự:
- Duyệt từng hành khách từ đầu đến cuối.
- Trường hợp tốt nhất: O(1), khi mã cần tìm ở vị trí đầu tiên.
- Trường hợp xấu nhất: O(n), khi mã ở cuối hoặc không tồn tại.
- Bộ nhớ phụ: O(1).

Tìm có dừng sớm (find_early_stop):
- Dựa vào danh sách đã được sắp xếp tăng dần theo mã.
- Khi mã hiện tại lớn hơn mã cần tìm, có thể kết luận mã cần tìm không tồn tại ở phía sau.
- Trường hợp tốt nhất: O(1), khi tìm thấy ngay ở đầu hoặc dừng ngay tại phần tử đầu tiên.
- Trường hợp xấu nhất: O(n), khi mã ở cuối hoặc lớn hơn tất cả mã trong danh sách.
- Bộ nhớ phụ: O(1).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê
Khi thêm một hành khách, chương trình cần thực hiện hai công việc:
Bước 1 - Tìm vị trí chèn
Bước 2 - Chèn hành khách

Tổng chi phí:

- Tìm vị trí: O(n) trong trường hợp xấu nhất.
- Chèn: O(n) trong trường hợp xấu nhất.
- Tổng thời gian: O(n) vì O(n) + O(n) = O(n).
- Bộ nhớ phụ: O(1) nếu chỉ xét các biến tạm và không tạo thêm danh sách phụ.

chức năng 4 chỉ cần bộ nhớ phụ O(1) vì hàm baggage_stats() chỉ sử dụng hai biến tích lũy:

total_kg: lưu tổng số kg hành lý.

over_limit: đếm số hành khách có hành lý vượt 20 kg.

Chương trình duyệt trực tiếp danh sách hành khách, cập nhật hai biến trên và không tạo danh sách mới, không lưu từng hành khách vào cấu trúc phụ.

Do đó, dù có n hành khách thì số biến phụ vẫn không đổi.