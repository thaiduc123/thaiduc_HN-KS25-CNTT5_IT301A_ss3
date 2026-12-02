# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem kho | list| in từng sách | Kho sách đang trống|
| 2. Nhập sách | Mã sách (str), số lượng (str), tên (str), giá (str), |cộng số lượng vào tồn kho | in lỗi|
| 3. Bán |  Mã sách (str), số lượng bán (str).| Trừ số lượng tồn, in kết quả| báo lỗi|
| 4. Top 3 sách tồn nhiều nhất | list books | In 3 sách tồn nhiều nhất | Kho sách đang trống.|
| Menu | Lựa chọn (list)| Nhập lựa chọn|Lựa chọn không hợp lệ |

## 2. Luồng chương trình
1. Khởi tạo danh sách kho bằng hàm make_books
2. Hiển thị menu chính gồm 
3. Nhập lựa chọn 
4. Kiểm tra lựa chọn:
   - 1: gọi show_books để xem kho sách.
   - 2: gọi receive_menu để nhập sách.
   - 3: gọi sell_menu để bán sách.
   - 4: gọi top_menu để xem Top 3.
   - 5: kết thúc chương trình.
   - Trường hợp khác: in thông báo lựa chọn không hợp lệ.
5. Quay lại hiển thị menu nếu người dùng chưa thoát.
## 3. Top 3 và thứ tự của kho; bộ nhớ phụ
Vì sao không được sắp xếp trực tiếp danh sách kho?
- Nếu sắp xếp trực tiếp books, thứ tự các đầu sách ban đầu sẽ bị thay đổi, không đúng yêu cầu vì chức năng Top 3 chỉ có nhiệm vụ hiển thị các sách tồn nhiều nhất, không được làm thay đổi thứ tự

Cách giải quyết:

Trong top_stock
- Tạo danh sách mới bằng cách sao chép từng đầu sách: result = books
- Sắp xếp danh sách result

Bộ nhớ phụ để tạo danh sách bản sao: O(n).
Tổng bộ nhớ phụ: O(n).
## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho| O(n) | Duyệt toàn bộ danh sách để in |
| 2. Nhập sách | O(n) | Phải tìm kiếm mã sách để kiểm tra sách đã tồn tại hay chưa|
| 3. Bán sách | O(n) | Phải tìm kiếm mã sách trong danh sách |
| 4. Top 3 sách tồn nhiều nhất | O(n²) | Tạo 1 bản sao, sau đó sắp xếp danh sách |

