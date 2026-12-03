# Đề tài 1: Thiết Kế Website Quản Lý Yêu Cầu Hỗ Trợ Kỹ Thuật

Repository thực hiện **Thực tập Đồ án Cơ sở ngành** – Khoa Công nghệ thông tin, Trường Kỹ thuật và Công nghệ, Trường Đại học Trà Vinh.

---

## 1. Thông tin tác giả & liên lạc
*(Điền thông tin cá nhân của bạn vào các khung `[...]` trước khi nộp)*

* **Tên đề tài:** Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật
* **Sinh viên thực hiện:** `[Họ và tên sinh viên]`
* **MSSV:** `[Mã số sinh viên]`
* **Lớp:** `[Mã lớp]`
* **Giảng viên hướng dẫn:** ThS. Nguyễn Nhứt Lam
* **Email liên hệ:** `[email@st.tvu.edu.vn]`
* **Số điện thoại:** `[0xxx.xxx.xxx]`
* **GitHub Repository:** `https://github.com/[tai-khoan]/csn-[malop]-[hotenkhongdau]-hotrokythuat`

> * Hướng dẫn cài đặt & sao lưu/phục hồi chi tiết: **[setup/HUONG_DAN_CAI_DAT.md](setup/HUONG_DAN_CAI_DAT.md)**
> * Từ điển thuật ngữ & thư viện phục vụ bảo vệ: **[scr/TU_DIEN_THUAT_NGU_VA_THU_VIEN.md](scr/TU_DIEN_THUAT_NGU_VA_THU_VIEN.md)**

---

## 2. Tổ chức cây thư mục Repository (theo Quy định Khoa CNTT – TVU)

```text
├── README.md                                  # Mô tả tổng quan, kiến trúc & thông tin liên lạc
├── .gitignore                                 # Loại trừ node_modules/, .env, tệp tạm khi push GitHub
├── setup/                                     # Cài đặt, CSDL thử nghiệm & kịch bản sao lưu/phục hồi
│   ├── HUONG_DAN_CAI_DAT.md                   # Hướng dẫn cài đặt Windows, MySQL, Docker & Backup/Restore
│   ├── install_and_run.ps1                    # Script tự động cài đặt & khởi chạy nhanh trên Windows
│   ├── backup_system.ps1                      # Script sao lưu Website (.zip) + MySQL (.sql) + SHA-256
│   ├── restore_system.ps1                     # Script phục hồi Website + CSDL có xác minh SHA-256
│   ├── schema_and_seed.sql                    # Bản sao CSDL MySQL đầy đủ lược đồ + 36 phiếu thử nghiệm
│   └── .env.example                           # File cấu hình mẫu môi trường
├── scr/                                       # Mã nguồn chương trình (source code) & dữ liệu thử nghiệm
│   ├── TU_DIEN_THUAT_NGU_VA_THU_VIEN.md       # Từ điển giải thích Angular, Node/Express, MySQL, JWT, SLA...
│   ├── database/
│   │   ├── schema.sql                         # Lược đồ MySQL 8.0 gồm 6 bảng chuẩn hóa 3NF + khóa ngoại
│   │   └── seed.sql                           # Dữ liệu mẫu chuẩn (8 người dùng, 4 danh mục, 36 yêu cầu)
│   ├── backend/                               # RESTful API (Node.js + Express.js + MySQL2 / SQLite demo)
│   │   ├── package.json
│   │   └── src/
│   │       ├── server.js, app.js              # Khởi động máy chủ hợp nhất API + Angular build
│   │       ├── config/                        # db.js, seedData.js, seedRunner.js
│   │       ├── middleware/auth.js             # Xác thực JWT HS256 & phân quyền RBAC 3 vai trò
│   │       ├── utils/                         # password.js (scrypt), jwt.js, sla.js, backupService.js
│   │       ├── routes/                        # auth, tickets, users, stats, backups (20 endpoints)
│   │       └── tests/api.test.js              # Bộ kiểm thử tự động tích hợp (10/10 ca ĐẠT)
│   ├── frontend/                              # Ứng dụng Web SPA (Angular 19 + TypeScript)
│   │   ├── package.json, angular.json
│   │   └── src/app/                           # 7 Standalone Components + Services + Route Guards
│   └── figures/                               # Logo TVU, 9 sơ đồ/biểu đồ 300 DPI & 5 ảnh giao diện thật
├── progress-report/                           # [Bắt buộc] Báo cáo tiến độ hàng tuần
│   ├── README.md
│   └── tuan-01.md .. tuan-04.md
├── thesis/                                    # [Bắt buộc] Tài liệu báo cáo & thuyết trình Đồ án
│   ├── doc/                                   # Quyển báo cáo Word (.docx) chuẩn TVU
│   ├── abs/                                   # Bộ Slide thuyết trình PowerPoint 16:9 (.pptx)
│   ├── pdf/, html/, refs/                     # Bản PDF, tài liệu web và tài liệu tham khảo IEEE
│   └── *.py                                   # Script tái tạo biểu đồ, báo cáo Word & Slide tự động
├── soft/                                      # Danh mục phần mềm & công cụ sử dụng
│   └── README.md
└── docker/                                    # Triển khai đồng bộ 3 container bằng Docker Compose
    ├── Dockerfile.backend
    ├── Dockerfile.frontend
    ├── nginx.conf
    └── docker-compose.yml                     # MySQL 8.0 + Express Backend + Angular Nginx Frontend
```

---

## 3. Đối chiếu yêu cầu Đề tài 1 với mã nguồn

| Yêu cầu Đề tài 1 | Xử lý Backend (Express + MySQL) | Giao diện Frontend (Angular 19) |
| :--- | :--- | :--- |
| Gửi yêu cầu hỗ trợ khi gặp sự cố | `POST /api/tickets` (Multer upload) | `TicketCreateComponent` (`/tickets/new`) |
| Phân loại: Phần mềm, Phần cứng, Mạng, Tài khoản | Bảng `categories`, `GET /api/tickets/categories` | Chọn 4 danh mục chuẩn + bộ lọc danh mục |
| Quản lý mức độ ưu tiên & SLA | `utils/sla.js`, `PATCH /api/tickets/:id/priority` | Badge 4 mức ưu tiên (2h / 8h / 24h / 72h) |
| Phân công người phụ trách xử lý | `PATCH /api/tickets/:id/assign`, `GET /api/users/technicians` | `TicketDetailComponent` (chọn KTV kèm tải) |
| Cập nhật trạng thái Tiếp nhận → Đang xử lý → Hoàn thành | `PATCH /api/tickets/:id/status` + bảng `ticket_history` | Stepper 3 bước + Nhật ký lịch sử thay đổi |
| Tìm kiếm & thống kê theo loại, trạng thái, thời gian | `GET /api/tickets`, `export/csv`, `GET /api/stats/overview` | `TicketListComponent` & `DashboardComponent` |
| Sao lưu và phục hồi Website, Cơ sở dữ liệu | `utils/backupService.js`, `/api/backups/*` & `setup/*.ps1` | `BackupRestoreComponent` (`/backup`) |

---

## 4. Khởi chạy nhanh

### Cách 1: Chạy nhanh trên Windows (Dự phòng khi máy không có Docker — chỉ cần Node.js)
```powershell
powershell -ExecutionPolicy Bypass -File .\setup\install_and_run.ps1
```
Mở trình duyệt tại **`http://localhost:3000`**.

### Cách 2: Chạy đầy đủ với MySQL 8.0 bằng Docker Compose (Chỉ cần Docker Desktop)
> **Lưu ý:** Mở sẵn **Docker Desktop** (Engine running). Hệ thống mặc định chạy trên các cổng `4200` (Web), `3001` (API) và `3307` (MySQL) để tránh trùng với dịch vụ cổng `3000`/`3306` có sẵn trên máy (có thể đổi bằng biến môi trường `FRONTEND_PORT`, `BACKEND_PORT`, `MYSQL_PORT`).
```bash
cd docker
docker compose up --build -d
```
Mở trình duyệt tại **`http://localhost:4200`** (Backend API tại `http://localhost:3001/api/health`).

### Tài khoản thử nghiệm (1-click trên màn hình đăng nhập)
| Vai trò | Email | Mật khẩu |
| :--- | :--- | :--- |
| Quản trị viên (Admin) | `admin@tvu.edu.vn` | `Admin@123` |
| Kỹ thuật viên (KTV Mạng) | `ktv.minh@tvu.edu.vn` | `Tech@123` |
| Kỹ thuật viên (KTV Phần mềm/TK) | `ktv.ha@tvu.edu.vn` | `Tech@123` |
| Người dùng (Sinh viên) | `sv.an@st.tvu.edu.vn` | `User@123` |
