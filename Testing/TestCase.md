

# TEST CASE - QUAN LUC TRA SUA

## 1. Mục đích kiểm thử

Kiểm tra tính chính xác và khả năng hoạt động của các chức năng trong phần mềm Quản lý Lục Trà Sữa, bao gồm đăng nhập, quản lý sản phẩm, quản lý khách hàng, bán hàng, hóa đơn, kho và thống kê doanh thu.

## 2. Môi trường kiểm thử

- Phần mềm: Quản lý Lục Trà Sữa.
- Ngôn ngữ lập trình: C#.
- Giao diện: Windows Forms.
- Cơ sở dữ liệu: SQL Server.
- Người kiểm thử: Thành viên 6.
- Ngày kiểm thử: Cập nhật khi thực hiện.

## 3. Danh sách Test Case

### 3.1. Kiểm thử đăng nhập

| Mã | Dữ liệu đầu vào | Các bước thực hiện | Kết quả mong đợi |
|---|---|---|---|
| TC01 | Tài khoản và mật khẩu hợp lệ | Nhập thông tin và nhấn Đăng nhập | Đăng nhập thành công |
| TC02 | Tài khoản không tồn tại | Nhập tài khoản sai và mật khẩu bất kỳ | Hiển thị thông báo lỗi |
| TC03 | Mật khẩu không chính xác | Nhập tài khoản đúng và mật khẩu sai | Không cho phép đăng nhập |
| TC04 | Bỏ trống tài khoản | Để trống tài khoản, nhập mật khẩu và nhấn Đăng nhập | Yêu cầu nhập tài khoản |
| TC05 | Bỏ trống mật khẩu | Nhập tài khoản, để trống mật khẩu và nhấn Đăng nhập | Yêu cầu nhập mật khẩu |

### 3.2. Kiểm thử quản lý sản phẩm

| Mã | Dữ liệu đầu vào | Các bước thực hiện | Kết quả mong đợi |
|---|---|---|---|
| TC06 | Tên, giá và thông tin sản phẩm hợp lệ | Mở Sản phẩm, nhập thông tin và nhấn Thêm | Sản phẩm được lưu |
| TC07 | Thông tin sản phẩm mới | Chọn sản phẩm, sửa thông tin và nhấn Lưu | Thông tin được cập nhật |
| TC08 | Sản phẩm cần xóa | Chọn sản phẩm và xác nhận xóa | Sản phẩm được xóa theo quy định |
| TC09 | Tên sản phẩm cần tìm | Nhập tên vào ô tìm kiếm | Hiển thị sản phẩm phù hợp |

### 3.3. Kiểm thử quản lý khách hàng

| Mã | Dữ liệu đầu vào | Các bước thực hiện | Kết quả mong đợi |
|---|---|---|---|
| TC10 | Họ tên và thông tin khách hàng hợp lệ | Mở Khách hàng, nhập thông tin và nhấn Thêm | Khách hàng được lưu |
| TC11 | Thông tin khách hàng cần sửa | Chọn khách hàng, thay đổi thông tin và lưu | Thông tin được cập nhật |
| TC12 | Tên khách hàng cần tìm | Nhập từ khóa tìm kiếm | Hiển thị khách hàng phù hợp |

### 3.4. Kiểm thử bán hàng và hóa đơn

| Mã | Dữ liệu đầu vào | Các bước thực hiện | Kết quả mong đợi |
|---|---|---|---|
| TC13 | Thông tin đơn hàng hợp lệ | Mở Bán hàng, chọn sản phẩm và tạo hóa đơn | Hóa đơn được tạo |
| TC14 | Nhiều sản phẩm khác nhau | Thêm nhiều sản phẩm vào đơn hàng | Hiển thị đầy đủ sản phẩm |
| TC15 | Đơn giá và số lượng hợp lệ | Thêm sản phẩm và kiểm tra tổng tiền | Tổng tiền được tính chính xác |
| TC16 | Số lượng mua lớn hơn tồn kho | Nhập số lượng vượt tồn kho | Hệ thống từ chối hoặc thông báo phù hợp |
| TC17 | Đơn hàng hợp lệ | Xác nhận lưu hóa đơn | Hóa đơn được lưu vào hệ thống |

### 3.5. Kiểm thử quản lý kho

| Mã | Dữ liệu đầu vào | Các bước thực hiện | Kết quả mong đợi |
|---|---|---|---|
| TC18 | Sản phẩm và số lượng nhập hợp lệ | Mở Kho, thực hiện nhập kho | Số lượng tồn kho được cập nhật chính xác |
| TC19 | Sản phẩm đã có trong kho | Mở chức năng xem tồn kho | Hiển thị đúng số lượng tồn kho |

### 3.6. Kiểm thử thống kê doanh thu

| Mã | Dữ liệu đầu vào | Các bước thực hiện | Kết quả mong đợi |
|---|---|---|---|
| TC20 | Khoảng thời gian một ngày có dữ liệu | Mở Thống kê và chọn ngày cần xem | Hiển thị doanh thu đúng trong ngày |
| TC21 | Khoảng thời gian một tháng có dữ liệu | Mở Thống kê và chọn tháng cần xem | Hiển thị doanh thu đúng trong tháng |

## 4. Bảng ghi nhận kết quả kiểm thử

| Mã | Kết quả thực tế | Trạng thái | Ghi chú |
|---|---|---|---|
| TC01 | Chưa thực hiện | Chưa thực hiện | |
| TC02 | Chưa thực hiện | Chưa thực hiện | |
| TC03 | Chưa thực hiện | Chưa thực hiện | |
| TC04 | Chưa thực hiện | Chưa thực hiện | |
| TC05 | Chưa thực hiện | Chưa thực hiện | |
| TC06 | Chưa thực hiện | Chưa thực hiện | |
| TC07 | Chưa thực hiện | Chưa thực hiện | |
| TC08 | Chưa thực hiện | Chưa thực hiện | |
| TC09 | Chưa thực hiện | Chưa thực hiện | |
| TC10 | Chưa thực hiện | Chưa thực hiện | |
| TC11 | Chưa thực hiện | Chưa thực hiện | |
| TC12 | Chưa thực hiện | Chưa thực hiện | |
| TC13 | Chưa thực hiện | Chưa thực hiện | |
| TC14 | Chưa thực hiện | Chưa thực hiện | |
| TC15 | Chưa thực hiện | Chưa thực hiện | |
| TC16 | Chưa thực hiện | Chưa thực hiện | |
| TC17 | Chưa thực hiện | Chưa thực hiện | |
| TC18 | Chưa thực hiện | Chưa thực hiện | |
| TC19 | Chưa thực hiện | Chưa thực hiện | |
| TC20 | Chưa thực hiện | Chưa thực hiện | |
| TC21 | Chưa thực hiện | Chưa thực hiện | |

## 5. Tổng kết kiểm thử

- Tổng số Test Case: 21.
- Số trường hợp đạt: Cập nhật sau khi kiểm thử.
- Số trường hợp không đạt: Cập nhật sau khi kiểm thử.
- Số trường hợp chưa thực hiện: Cập nhật sau khi kiểm thử.
- Số lỗi phát hiện: Cập nhật sau khi kiểm thử.

## 6. Ghi chú

- Chỉ đánh dấu Đạt khi kết quả thực tế phù hợp với kết quả mong đợi.
- Nếu kết quả khác mong đợi, đánh dấu Không đạt và ghi nhận lỗi trong Bug Report.
- Nếu chưa chạy kiểm thử, giữ trạng thái Chưa thực hiện.
- Người kiểm thử: Thành viên 6.


Cap nhat sau khi chay phan mem:
- Ket qua thuc te
- Trang thai: Dat / Khong dat
- Loi phat hien
- Nguoi kiem thu
