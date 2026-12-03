# Báo Cáo Tiến Độ Thực Tập Đồ Án Cơ Sở Ngành – Tuần 01

* **Đề tài:** Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật (Đề tài số 1)
* **Sinh viên thực hiện:** `[Họ và tên sinh viên]` – MSSV: `[Mã số sinh viên]` – Lớp: `[Mã lớp]`
* **Giảng viên hướng dẫn:** ThS. Nguyễn Nhứt Lam

---

## 1. Công việc đã hoàn thành
1. Khởi tạo cấu trúc kho mã nguồn chuẩn quy định Khoa CNTT – ĐH Trà Vinh (`setup/`, `scr/`, `progress-report/`, `thesis/`, `soft/`, `docker/`, `README.md`).
2. Khảo sát nghiệp vụ IT Helpdesk theo chuẩn ITSM/ITIL, so sánh osTicket, GLPI và Jira Service Management.
3. Thiết kế Sơ đồ Use Case tổng thể (3 vai trò, 10 ca sử dụng), Kiến trúc 3 tầng, Biểu đồ tuần tự và Sơ đồ trạng thái gắn chính sách SLA.
4. Thiết kế cơ sở dữ liệu MySQL 8.0 gồm 6 bảng chuẩn hóa 3NF (`scr/database/schema.sql`) và xây dựng dữ liệu thử nghiệm 36 phiếu, 4 danh mục, 8 người dùng (`scr/database/seed.sql`).

## 2. Kế hoạch tuần tiếp theo
* Hiện thực toàn bộ 20 điểm cuối RESTful API trên Node.js + Express.js kèm xác thực JWT, băm mật khẩu scrypt, RBAC và dịch vụ sao lưu/phục hồi.
* Viết bộ kiểm thử tích hợp tự động xác minh nghiệp vụ Backend.
