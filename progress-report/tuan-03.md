# Báo Cáo Tiến Độ Thực Tập Đồ Án Cơ Sở Ngành – Tuần 03

* **Đề tài:** Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật (Đề tài số 1)
* **Sinh viên thực hiện:** `[Họ và tên sinh viên]` – MSSV: `[Mã số sinh viên]` – Lớp: `[Mã lớp]`
* **Giảng viên hướng dẫn:** ThS. Nguyễn Nhứt Lam

---

## 1. Công việc đã hoàn thành
1. Xây dựng hoàn chỉnh ứng dụng Frontend Angular 19 (`scr/frontend/src/app/`) với 7 màn hình Standalone Components:
   * Đăng nhập & Đăng ký (`LoginComponent`) kèm nút đăng nhập nhanh 3 vai trò thử nghiệm.
   * Dashboard thống kê (`DashboardComponent`) hiển thị KPI, phân loại 4 danh mục, trạng thái, xu hướng 6 tháng, mức ưu tiên và hiệu suất KTV.
   * Danh sách & lọc đa tiêu chí (`TicketListComponent`) kèm xuất CSV.
   * Gửi yêu cầu mới (`TicketCreateComponent`) chọn danh mục, mức ưu tiên SLA và ảnh chụp lỗi.
   * Chi tiết phiếu (`TicketDetailComponent`) với Stepper 3 bước, phân công KTV, cập nhật trạng thái, bình luận và nhật ký lịch sử.
   * Quản lý người dùng (`UserManagementComponent`) và Sao lưu & Phục hồi (`BackupRestoreComponent`).
2. Biên dịch thành công gói production Angular (`ng build --configuration production`: 100,19 kB transfer, 0 lỗi).
3. Viết hoàn chỉnh kịch bản Docker Compose (`docker/`) và script PowerShell sao lưu – phục hồi kiểm chứng SHA-256 (`setup/backup_system.ps1`, `setup/restore_system.ps1`).

## 2. Kế hoạch tuần tiếp theo
* Chụp ảnh giao diện thực tế, sinh biểu đồ 300 DPI, hoàn thiện quyển Báo cáo Word chuẩn TVU và Slide thuyết trình bảo vệ.
