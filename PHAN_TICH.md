# Phân tích và thiết kế bộ lọc giá Nguyễn Kim

## 1. Input / Output

Giá nhập là chuỗi, có thể có dấu chấm phân cách hàng nghìn. Hàm `check_price` chuyển giá sang số nguyên trong đoạn từ 0 đến 200.000.000 đồng. Ví dụ dưới đây dùng danh mục mẫu 8 sản phẩm.

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Trường hợp biên |
|---|---|---|---|
| 1. Xem danh mục | Phím `1` | In từng dòng theo giá rồi theo mã, cuối cùng in `Có 8 sản phẩm` | Danh mục rỗng in `Có 0 sản phẩm`. |
| 2.1. Trong khoảng | Hai giá `3.990.000`, `8990000` | NK1002, NK1005, NK1001, NK1004, NK1008. In `Có 5 sản phẩm`. | Từ 4 đến 6 triệu in `Có 0 sản phẩm`. Hai đầu cùng bằng 3.990.000 lấy đủ NK1002 và NK1005. |
| 2.2. Dưới mức giá | `3990000` | Chỉ có NK1007. In `Có 1 sản phẩm`. | Mức 0 cho danh sách rỗng. |
| 2.3. Từ mức giá trở lên | `12990000` | NK1003, NK1006. In `Có 2 sản phẩm`. | Mức 30 triệu cho danh sách rỗng. |
| 2.4. Quay lại | Phím `4` ở menu phụ | Trở về menu chính | Không hỏi giá. |
| 3. Gợi ý | Ngân sách `8990000` | Vừa túi tiền nhất là NK1008. Rẻ nhất vượt ngân sách là NK1003. | Với 2 triệu, dòng đầu ghi `không có`. Với 30 triệu, dòng sau ghi `không có`. Nếu danh mục rỗng, cả hai dòng đều ghi `không có`. |
| 4. Thêm sản phẩm | `3990000`, `nk1009`, `Quạt điều hòa` | `Đã thêm NK1009 ở vị trí 4`, ngay sau NK1002 và NK1005 trong nhóm cùng giá | Nếu dữ liệu sai, danh mục và tập mã đều giữ nguyên. |
| 5. Thoát | Phím `5` | Sau khi thêm một sản phẩm, in `Danh mục có 9 sản phẩm. Tạm biệt!` | Dùng số lượng hiện tại. |

**Thông báo khi nhập sai**

| Dữ liệu | Thông báo |
|---|---|
| Giá âm, lớn hơn 200.000.000, có chữ hoặc rỗng | `Lỗi: Giá phải là số nguyên từ 0 đến 200000000` |
| Từ 9 triệu đến 3 triệu | `Lỗi: Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ` |
| Menu phụ chọn 7 | `Lỗi: Lựa chọn lọc phải từ 1 đến 4` |
| Mã NK10 | `Lỗi: Mã sản phẩm phải có dạng NK và 4 chữ số` |
| Mã nk1001 đã có | `Lỗi: Mã sản phẩm đã có: NK1001` |
| Tên trống hoặc quá 40 ký tự sau khi bỏ khoảng trắng hai đầu | `Lỗi: Tên sản phẩm phải có từ 1 đến 40 ký tự` |
| Menu chính chọn 9 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình và menu phụ

1. Gọi `make_catalog()` và tạo tập `codes` một lần. Hiện menu chính và đọc lựa chọn.
2. Chọn 1 để in danh mục bằng `show_rows`. Chọn 2 để mở menu phụ, chọn một kiểu lọc, đọc giá và in kết quả kèm tổng. Phím 4 ở menu phụ quay lại ngay.
3. Chọn 3 để đọc ngân sách, gọi `suggest` và in hai dòng gợi ý. Mỗi sản phẩm được hiển thị theo mẫu `mã | tên | giá`.
4. Chọn 4 để kiểm tra giá, chuẩn hóa mã thành chữ hoa, kiểm tra trùng và kiểm tra tên. Tìm vị trí chèn, thêm sản phẩm rồi cập nhật tập mã. Hàm trả chỉ số từ 0, màn hình cộng 1 khi in.
5. Chọn 5 để in số lượng và dừng. Sau mỗi thao tác khác, kể cả khi bắt được `ValueError`, quay lại menu chính.

## 3. Mốc tìm và bảng vị trí trên dữ liệu mẫu

Đặt `L(p) = bisect_left(catalog, (p,))`. Python so sánh tuple từ trái sang phải. Khi hai tuple trùng toàn bộ phần đầu của tuple ngắn hơn, tuple ngắn hơn đứng trước. Do đó `(p,) < (p, mã, tên)` với mọi sản phẩm giá p. L(p) là số sản phẩm có giá nhỏ hơn p.

| Truy vấn | Mốc và cách lấy kết quả |
|---|---|
| Trong khoảng [low, high] | `catalog[L(low):L(high + 1)]` |
| Dưới p | `catalog[:L(p)]` |
| Từ p trở lên | `catalog[L(p):]` |
| Ngân sách b | Đặt `i = L(b + 1)`. Lấy phần tử `i - 1` nếu `i > 0` và phần tử `i` nếu `i < len(catalog)`. Bên nào thiếu trả `None`. |
| Chèn sản phẩm | `bisect_left(catalog, (price, code))` để so giá trước, mã sau. |

Chỉ số trong bảng tính từ 0, trước khi thêm sản phẩm.

| Mốc p (đồng) | L(p) | L(p + 1) | Mã tại chỉ số L(p) |
|---:|---:|---:|---|
| 3.990.000 | 1 | 3 | NK1002 |
| 4.000.000 | 3 | 3 | NK1001 |
| 8.990.000 | 4 | 6 | NK1004 |
| 9.000.000 | 6 | 6 | NK1003 |

Với ngân sách 8.990.000 đồng, i bằng 6. Chỉ số 5 là NK1008, sản phẩm cuối cùng vừa túi tiền. Chỉ số 6 là NK1003, sản phẩm đầu tiên vượt ngân sách.

## 4. Vì sao dùng mốc giá đến cộng 1

Lát cắt loại chỉ số dừng. Vì giá là số nguyên, điều kiện `giá <= high` tương đương `giá < high + 1`. Khoảng mẫu lấy `catalog[1:6]`, đủ 5 sản phẩm ở chỉ số 1 đến 5.

`bisect_right(catalog, (8990000,))` trả 4 vì không có tuple sản phẩm nào bằng tuple một phần tử này. Cả NK1004 và NK1008 đều lớn hơn tuple ngắn, nên lát cắt `[1:4]` sẽ bỏ sót hai món đúng giá đến. Mốc `(8990001,)` đưa điểm dừng đến chỉ số 6.

## 5. Big-O

Gọi n là số sản phẩm và r là số sản phẩm được trả về.

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Tìm một hoặc hai mốc bằng tìm kiếm nhị phân | O(log n) | O(1) |
| Lọc và tạo list mới bằng lát cắt | O(log n + r) | O(r) cho kết quả |
| Gợi ý theo ngân sách | O(log n) | O(1) |
| Xem toàn bộ danh mục | O(n) | O(1) ngoài dữ liệu in |
| Thêm sản phẩm | O(n) ở trường hợp xấu nhất | Tập mã dùng O(n) cho cả danh mục |

Tạo tập mã ban đầu tốn trung bình O(n). Kiểm tra và thêm mã vào tập tốn trung bình O(1). Tìm vị trí chèn tốn O(log n), nhưng chèn đầu list có thể làm dịch cả n phần tử.

Bộ kiểm tra chạy 2.000 lượt lọc khoảng và 20.000 lượt gợi ý trên 100.000 sản phẩm trong giới hạn 2 giây. Các hàm truy vấn không dùng vòng lặp.
