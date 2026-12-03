# BUG REPORT - QUAN LUC TRA SUA

## 1. Mục đích

Ghi nhận, mô tả và theo dõi các lỗi phát hiện trong quá trình kiểm thử phần mềm Quản lý Lục Trà Sữa.

## 2. Thông tin lỗi

| Trường | Nội dung |
|---|---|
| Mã lỗi | BUG001 |
| Tên lỗi | Lỗi đăng nhập |
| Chức năng | Đăng nhập |
| Test Case liên quan | TC01 - TC05 |
| Mức độ nghiêm trọng | Cao (cần xác nhận) |
| Người phát hiện | Thành viên 6 |
| Ngày phát hiện | Cập nhật khi kiểm thử |
| Trạng thái | Chưa xác nhận |

## 3. Mô tả lỗi

Ghi nhận vấn đề liên quan đến quá trình đăng nhập nếu kết quả thực tế không đúng với kết quả mong đợi.

## 4. Điều kiện và môi trường xảy ra lỗi

- Phần mềm: Quản lý Lục Trà Sữa.
- Giao diện: Windows Forms.
- Cơ sở dữ liệu: SQL Server.
- Điều kiện: Có tài khoản kiểm thử phù hợp.

## 5. Các bước tái hiện

1. Mở phần mềm.
2. Truy cập giao diện đăng nhập.
3. Nhập thông tin tài khoản kiểm thử.
4. Nhấn nút Đăng nhập.
5. Ghi nhận kết quả hiển thị.

## 6. Kết quả mong đợi

- Tài khoản hợp lệ được đăng nhập thành công.
- Tài khoản không hợp lệ không được phép truy cập.
- Hệ thống hiển thị thông báo phù hợp khi thông tin đăng nhập sai hoặc bị bỏ trống.

## 7. Kết quả thực tế

Chưa xác nhận. Cập nhật nội dung cụ thể sau khi thực hiện kiểm thử.

## 8. Hướng xử lý đề xuất

- Kiểm tra chức năng xác thực tài khoản và mật khẩu.
- Kiểm tra kết nối cơ sở dữ liệu.
- Kiểm tra điều kiện nhập liệu.
- Kiểm tra thông báo khi đăng nhập không thành công.

## 9. Theo dõi xử lý lỗi

| Nội dung | Trạng thái |
|---|---|
| Xác nhận lỗi thực tế | Chưa thực hiện |
| Người phụ trách xử lý | Cập nhật khi phân công |
| Ngày sửa lỗi | Cập nhật sau khi xử lý |
| Kiểm thử lại | Chưa thực hiện |

## 10. Ghi chú

- BUG001 hiện là mã ghi nhận dự kiến, chưa khẳng định lỗi đã xảy ra.
- Chỉ chuyển trạng thái sang Đã xác nhận khi có kết quả kiểm thử chứng minh.
- Nếu phát hiện lỗi khác, tạo mã mới như BUG002, BUG003 và ghi rõ Test Case liên quan.
