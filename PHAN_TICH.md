# PHÂN TÍCH BÀI 5 - ĐIỆN MÁY XANH PRICE SORT CLI

## 1. Phân tích Input / Output

### Chức năng 1: Xem sản phẩm theo giá

**Input:**
- Danh sách sản phẩm gồm mã, tên và giá.
- Lựa chọn thuật toán: Selection sort, Bubble sort hoặc Insertion sort.

**Output:**
- Danh sách sản phẩm được sắp xếp theo giá tăng dần.
- Nếu hai sản phẩm bằng giá thì mã nhỏ hơn đứng trước.
- Số phép so sánh của thuật toán.

**Trường hợp đặc biệt:**
- Nếu chọn thuật toán không nằm trong khoảng 1 đến 3, chương trình thông báo lựa chọn không hợp lệ.
- Nếu danh sách đã được sắp xếp, Bubble sort và Insertion sort có thể dừng sớm.

### Chức năng 2: Thêm sản phẩm

**Input:**
- Mã sản phẩm.
- Tên sản phẩm.
- Giá sản phẩm.

**Output:**
- Thêm thành công và hiển thị mã sản phẩm.
- Nếu dữ liệu không hợp lệ thì hiển thị thông báo lỗi.

**Các trường hợp kiểm tra:**
- Mã phải có dạng DMX và 3 chữ số.
- Mã không được trùng với sản phẩm đã có.
- Tên sản phẩm không được để trống.
- Giá phải là số nguyên từ 10 đến 100000.
- Nếu có lỗi thì danh sách sản phẩm không bị thay đổi.

### Chức năng 3: Đo thời gian

**Input:**
- Số lượng sản phẩm: 500, 1000, 2000.
- Dữ liệu sản phẩm ngẫu nhiên được tạo bằng random.Random(5).

**Output:**
- Bảng thời gian thực hiện Selection sort, Bubble sort và Insertion sort.
- Đơn vị thời gian là mili giây.

### Chức năng 4: Thoát

**Input:** Người dùng chọn 4.

**Output:** In thông báo "Tạm biệt!" và kết thúc chương trình.

---

## 2. Phân tích luồng chương trình

1. Khởi tạo danh sách sản phẩm bằng make_products().
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Nếu chọn 1:
   - Hiển thị menu phụ.
   - Người dùng chọn một trong ba thuật toán.
   - Gọi sort_products().
   - Hiển thị danh sách đã sắp xếp và số phép so sánh.
5. Nếu chọn 2:
   - Nhập mã, tên và giá.
   - Gọi add_product().
   - Kiểm tra dữ liệu và thêm sản phẩm nếu hợp lệ.
6. Nếu chọn 3:
   - Gọi bench() với các kích thước 500, 1000 và 2000.
   - Hiển thị bảng thời gian.
7. Nếu chọn 4:
   - In thông báo tạm biệt.
   - Kết thúc chương trình.
8. Nếu lựa chọn không hợp lệ:
   - In thông báo lỗi.
   - Quay lại menu chính.

---

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

### Dữ liệu ban đầu

| Mã | Tên | Giá |
|---|---|---:|
| DMX104 | Nồi cơm điện | 1290 |
| DMX101 | Quạt đứng | 690 |
| DMX107 | Máy xay sinh tố | 890 |
| DMX102 | Bàn ủi hơi nước | 690 |
| DMX110 | Lò vi sóng | 2190 |

### Selection sort

- Lượt 1: Tìm sản phẩm nhỏ nhất trong 5 sản phẩm, có 4 phép so sánh.
- Lượt 2: Tìm sản phẩm nhỏ nhất trong 4 sản phẩm còn lại, có 3 phép so sánh.
- Lượt 3: Có 2 phép so sánh.
- Lượt 4: Có 1 phép so sánh.

Tổng số phép so sánh: 4 + 3 + 2 + 1 = 10.

### Bubble sort

- Lượt 1: Có 4 phép so sánh.
- Lượt 2: Có 3 phép so sánh.
- Lượt 3: Có 2 phép so sánh.
- Sau lượt 3 không còn đổi chỗ nên thuật toán dừng.

Tổng số phép so sánh: 4 + 3 + 2 = 9.

### Insertion sort

- Lượt 1: Có 1 phép so sánh.
- Lượt 2: Có 2 phép so sánh.
- Lượt 3: Có 3 phép so sánh.
- Lượt 4: Có 1 phép so sánh.

Tổng số phép so sánh: 1 + 2 + 3 + 1 = 7.

### Kết quả

| Thuật toán | Số phép so sánh |
|---|---:|
| Selection sort | 10 |
| Bubble sort | 9 |
| Insertion sort | 7 |

---

## 4. Đo thời gian chạy

**Môi trường kiểm thử:**
- Python: [Điền phiên bản Python trên máy]
- Hệ điều hành: [Điền hệ điều hành]
- Công cụ đo: timeit

Kết quả chạy thực tế:

| Số sản phẩm | Selection (ms) | Bubble (ms) | Insertion (ms) |
|---:|---:|---:|---:|
| 500 | [Điền kết quả] | [Điền kết quả] | [Điền kết quả] |
| 1000 | [Điền kết quả] | [Điền kết quả] | [Điền kết quả] |
| 2000 | [Điền kết quả] | [Điền kết quả] | [Điền kết quả] |

### Nhận xét

Khi số lượng sản phẩm tăng, thời gian chạy của các thuật toán thường tăng đáng kể.

Selection sort có độ phức tạp O(n²), Bubble sort trong trường hợp xấu nhất có độ phức tạp O(n²), Insertion sort trong trường hợp xấu nhất cũng có độ phức tạp O(n²).

Số phép so sánh là thước đo hữu ích để so sánh thuật toán vì nó ít phụ thuộc vào cấu hình máy tính hơn thời gian chạy thực tế.

Thời gian chạy thực tế có thể thay đổi giữa các máy tính. Vì vậy cần sử dụng cùng dữ liệu và điều kiện đo để so sánh công bằng.

---

## 5. Tự đánh giá

Qua bài tập, em hiểu cách hoạt động của ba thuật toán Selection sort, Bubble sort và Insertion sort.

Em biết cách đếm số phép so sánh, sử dụng cờ dừng sớm trong Bubble sort và giữ nguyên danh sách ban đầu khi thực hiện sắp xếp.

Em cũng hiểu cách sử dụng timeit để đo thời gian chạy và nhận thấy rằng số phép so sánh giúp đánh giá thuật toán ổn định hơn so với chỉ dựa vào thời gian chạy thực tế.
