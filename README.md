# QUAN-LUC-TRA-SUA

Website quản lý quán trà sữa được xây dựng bằng Python Flask và SQL Server.

## Chức năng
- Đăng nhập và đăng xuất
- Quản lý sản phẩm
- Quản lý khách hàng
- Quản lý nhân viên
- Tạo đơn hàng và xem chi tiết hóa đơn
- Quản lý nguyên liệu, nhập kho, xuất kho, cảnh báo tồn thấp
- Thống kê doanh thu và số đơn hàng

## 1. Chuẩn bị
- Python 3.11 hoặc 3.12 khuyến nghị
- SQL Server (Express/Developer đều được)
- ODBC Driver 18 for SQL Server
- VS Code

## 2. Tạo database
Mở SQL Server Management Studio và chạy:
```sql
IF DB_ID(N'QuanLucTraSua') IS NULL
    CREATE DATABASE QuanLucTraSua;
GO
```

## 3. Cài đặt trong VS Code (PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Nếu PowerShell chặn kích hoạt môi trường:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 4. Cấu hình kết nối
Mở `.env`, sửa `DATABASE_URL` theo máy của bạn.

Ví dụ Windows Authentication, thay `localhost` nếu SQL Server có instance khác:
```env
DATABASE_URL=mssql+pyodbc:///?odbc_connect=DRIVER%3D%7BODBC+Driver+18+for+SQL+Server%7D%3BSERVER%3Dlocalhost%3BDATABASE%3DQuanLucTraSua%3BTrusted_Connection%3Dyes%3BTrustServerCertificate%3Dyes
```
Nếu dùng SQL Server Authentication, tạo URL phù hợp với username/password của SQL Server; không gửi mật khẩu lên GitHub.

## 5. Tạo bảng và tài khoản admin
```powershell
python init_db.py
```
Tài khoản mặc định: `admin`  
Mật khẩu mặc định: `Admin@123`

Đổi mật khẩu mặc định trước khi đưa website lên mạng. Không dùng tài khoản mặc định cho môi trường thật.

## 6. Chạy website
```powershell
python app.py
```
Mở trình duyệt: http://127.0.0.1:5000

## 7. Chạy kiểm thử
```powershell
pytest -v
```
Test sử dụng SQLite tạm thời, không tác động database SQL Server.

## 8. Lưu ý
- Đây là bản nền tảng học tập. Cần bổ sung CSRF protection, audit log, quản lý giao dịch/hoàn tiền và chính sách sao lưu trước khi dùng thực tế.
- Đơn hàng hiện lưu sản phẩm và số lượng; phần trừ định mức nguyên liệu tự động chưa được triển khai vì cần công thức nguyên liệu cho từng món.
- Không đưa `.env`, mật khẩu, hoặc dữ liệu cá nhân lên GitHub.
