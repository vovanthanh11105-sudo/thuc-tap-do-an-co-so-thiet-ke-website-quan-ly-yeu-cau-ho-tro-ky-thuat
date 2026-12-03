# Hướng Dẫn Cài Đặt, Vận Hành & Sao Lưu – Phục Hồi Hệ Thống

Tài liệu hướng dẫn chi tiết cách cài đặt, chạy thử nghiệm và thực hiện sao lưu – phục hồi cho **Website Quản lý Yêu cầu Hỗ trợ Kỹ thuật (Đề tài 1)** trên máy tính Windows/Linux.

---

## 1. Yêu cầu môi trường
Bạn chỉ cần chọn **1 trong 2** môi trường sau để chạy ứng dụng trên máy bất kỳ:
* **Phương án A — Dùng Docker (Khuyên dùng, nhanh nhất trên máy khác):** Chỉ cần cài **Docker Desktop** (không cần cài riêng Node.js, Angular CLI, MySQL hay XAMPP) và có kết nối Internet ở lần build đầu tiên.
* **Phương án B — Chạy trực tiếp không dùng Docker:** Cài **Node.js** phiên bản `20.x` hoặc `22.x` trở lên (kèm `npm`); tùy chọn cài thêm **MySQL Server 8.0+** (hoặc dùng chế độ SQLite dự phòng có sẵn khi chạy demo nhanh).
* **Trình duyệt web hiện đại:** Google Chrome, Microsoft Edge hoặc Firefox.

---

## 2. Cách 1 — Triển khai trọn bộ bằng Docker Compose (Khuyên dùng với MySQL 8.0)

> **Lưu ý quan trọng trước khi chạy Docker:**
> * Phải mở sẵn **Docker Desktop** và chờ biểu tượng Docker báo **Engine running** (nếu chưa bật sẽ gặp lỗi `open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified`).
> * Mặc định Docker dùng 3 cổng `4200` (Website), `3001` (API) và `3307` (MySQL) để tránh xung đột với ứng dụng đang chạy ở cổng `3000` hoặc XAMPP/MySQL ở cổng `3306` (bên trong Docker, Backend vẫn kết nối MySQL qua cổng nội bộ `3306`). Nếu cần đổi cổng, chỉnh `FRONTEND_PORT`, `BACKEND_PORT`, `MYSQL_PORT` trong `docker/docker-compose.yml`.

1. Mở Terminal / PowerShell tại thư mục gốc dự án.
2. Chạy lệnh khởi động đồng bộ 3 dịch vụ (`mysql`, `backend`, `frontend`):
   ```powershell
   cd docker
   docker compose up --build -d
   ```
3. Container `tvu_helpdesk_mysql` tự động tạo CSDL `it_helpdesk_db`, nạp lược đồ `scr/database/schema.sql` và 36 phiếu thử nghiệm từ `scr/database/seed.sql`.
4. Truy cập ứng dụng:
   * **Website Angular:** `http://localhost:4200`
   * **Backend Healthcheck:** `http://localhost:3001/api/health`
5. Dừng hệ thống khi không dùng:
   ```powershell
   docker compose down
   ```

---

## 3. Cách 2 — Cài đặt và chạy trực tiếp trên Windows (Dự phòng khi máy không có Docker)

### Khởi chạy tự động 1 lệnh
```powershell
powershell -ExecutionPolicy Bypass -File .\setup\install_and_run.ps1
```
Script sẽ tự cài thư viện Backend, biên dịch bản production Angular và mở máy chủ hợp nhất tại **`http://localhost:3000`**.

### Cấu hình kết nối MySQL cục bộ
1. Nạp CSDL mẫu bằng MySQL Workbench hoặc dòng lệnh:
   ```sql
   SOURCE setup/schema_and_seed.sql;
   ```
2. Sao chép `setup/.env.example` thành `scr/backend/.env` và cập nhật mật khẩu MySQL:
   ```env
   DB_CLIENT=mysql
   DB_HOST=127.0.0.1
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=mat_khau_mysql_cua_ban
   DB_NAME=it_helpdesk_db
   ```
3. Nếu máy chấm chưa bật dịch vụ MySQL, Backend tự động chuyển sang chế độ SQLite dự phòng (`scr/backend/data/it_helpdesk.sqlite`) và nạp đủ 36 phiếu thử nghiệm để trình diễn ngay không bị gián đoạn.

---

## 4. Chạy bộ kiểm thử tự động tích hợp
```powershell
node scr/backend/src/tests/api.test.js
```
Kết quả kỳ vọng: **`10/10 CA KIỂM THỬ ĐẠT 100%`** (gồm xác thực JWT, RBAC, CRUD phiếu, phân công, chuyển trạng thái, lọc/CSV, thống kê và sao lưu – xóa thử – phục hồi toàn vẹn).

---

## 5. Hướng dẫn Sao lưu & Phục hồi Website, Cơ sở dữ liệu

### Lớp 1: Trực tiếp trên giao diện Quản trị Website
1. Đăng nhập tài khoản Admin (`admin@tvu.edu.vn` / `Admin@123`).
2. Vào mục **Sao lưu & Phục hồi** (`/backup`).
3. Chọn phạm vi (*Cơ sở dữ liệu* hoặc *Toàn hệ thống Website & CSDL*), nhấn **Tạo bản sao lưu ngay**.
4. Hệ thống tạo đồng thời tệp `.sql` (chuẩn MySQL) và `.json`, cho phép **Tải về** hoặc nhấn **Phục hồi** ngay trên trình duyệt.

### Lớp 2: Script PowerShell tự động hóa (kèm kiểm chứng SHA-256)
* **Sao lưu Website + CSDL:**
  ```powershell
  .\setup\backup_system.ps1 -OutputRoot backups
  # Hoặc nếu đang chạy MySQL bằng Docker:
  .\setup\backup_system.ps1 -OutputRoot backups -UseDockerMySql
  ```
* **Phục hồi Website + CSDL từ thư mục sao lưu:**
  ```powershell
  .\setup\restore_system.ps1 -BackupFolder .\backups\full_backup_<TIMESTAMP> -RestoreWebsiteFiles
  # Nếu dùng Docker MySQL, thêm cờ -UseDockerMySql
  ```

---

## 6. Xử lý lỗi thường gặp trên Windows
* **Lỗi `open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified`:** Docker Desktop chưa được khởi động. Hãy mở ứng dụng **Docker Desktop** và chờ trạng thái *Engine running* rồi chạy lại `docker compose up --build -d`.
* **Lỗi trùng cổng `3306` / `3000` / `4200` khi chạy Docker:** Nếu máy đang chạy MySQL/XAMPP trên cổng `3306`, hãy tắt dịch vụ MySQL đó hoặc sửa `"3306:3306"` thành `"3307:3306"` trong `docker/docker-compose.yml` (tương tự đổi `"4200:80"` thành `"4201:80"` nếu trùng cổng web).
* **Lỗi `npm.ps1 cannot be loaded` (Execution Policy):** Dùng `npm.cmd install` thay vì `npm install`, hoặc chạy PowerShell với tham số `-ExecutionPolicy Bypass`.
* **Lỗi cổng `3000` đang bị chiếm khi chạy trực tiếp:** Đổi biến `PORT=3001` trong `scr/backend/.env`.
