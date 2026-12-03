# Báo Cáo Tiến Độ Thực Tập Đồ Án Cơ Sở Ngành – Tuần 02

* **Đề tài:** Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật (Đề tài số 1)
* **Sinh viên thực hiện:** `[Họ và tên sinh viên]` – MSSV: `[Mã số sinh viên]` – Lớp: `[Mã lớp]`
* **Giảng viên hướng dẫn:** ThS. Nguyễn Nhứt Lam

---

## 1. Công việc đã hoàn thành
1. Xây dựng hoàn chỉnh tầng Backend Express.js (`scr/backend/src/`):
   * Tầng kết nối CSDL `db.js` hỗ trợ MySQL (`mysql2/promise`) và SQLite dự phòng cho demo nhanh.
   * Bảo mật xác thực JWT HS256 (`utils/jwt.js`), băm mật khẩu `scrypt` (`utils/password.js`) và phân quyền RBAC (`middleware/auth.js`).
   * Nghiệp vụ quản lý phiếu yêu cầu (`routes/ticketRoutes.js`): tạo phiếu kèm upload ảnh `multer`, tự tính hạn SLA, phân công KTV, chuyển trạng thái Tiếp nhận → Đang xử lý → Hoàn thành, bình luận, lưu vết `ticket_history`, tìm kiếm đa tiêu chí và xuất báo cáo CSV.
   * API thống kê tổng hợp đa chiều (`routes/statsRoutes.js`) và dịch vụ Sao lưu – Phục hồi `.sql`/`.json` (`utils/backupService.js`, `routes/backupRoutes.js`).
2. Hoàn thiện và chạy bộ kiểm thử tự động tích hợp (`scr/backend/src/tests/api.test.js`): **10/10 ca kiểm thử đạt 100%**.

## 2. Kế hoạch tuần tiếp theo
* Xây dựng giao diện Frontend SPA bằng Angular 19 Standalone Components.
* Tích hợp các biểu đồ thống kê, màn hình điều phối xử lý và giao diện Quản trị Sao lưu – Phục hồi.
