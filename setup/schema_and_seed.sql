-- ============================================================================
-- HỆ THỐNG QUẢN LÝ YÊU CẦU HỖ TRỢ KỸ THUẬT (IT HELPDESK)
-- Cơ sở dữ liệu: MySQL 8.0+ (UTF-8mb4, InnoDB, Chuẩn hóa 3NF)
-- Khoa Công nghệ thông tin - Trường Kỹ thuật và Công nghệ - ĐH Trà Vinh
-- ============================================================================

SET NAMES utf8mb4;
SET CHARACTER SET utf8mb4;

CREATE DATABASE IF NOT EXISTS it_helpdesk_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE it_helpdesk_db;

SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS backup_logs;
DROP TABLE IF EXISTS ticket_history;
DROP TABLE IF EXISTS ticket_comments;
DROP TABLE IF EXISTS tickets;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS users;

SET FOREIGN_KEY_CHECKS = 1;

-- 1. Bảng người dùng (3 vai trò: user, technician, admin)
CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(150) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role ENUM('user', 'technician', 'admin') NOT NULL DEFAULT 'user',
  department VARCHAR(120) NOT NULL DEFAULT 'Khoa CNTT',
  phone VARCHAR(25) DEFAULT NULL,
  is_active TINYINT(1) NOT NULL DEFAULT 1,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX idx_users_role (role),
  INDEX idx_users_active (is_active)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 2. Bảng danh mục sự cố (Phần mềm, Phần cứng, Mạng, Tài khoản)
CREATE TABLE categories (
  id INT AUTO_INCREMENT PRIMARY KEY,
  code VARCHAR(32) NOT NULL UNIQUE,
  name VARCHAR(100) NOT NULL,
  description VARCHAR(255) DEFAULT NULL,
  default_sla_hours INT NOT NULL DEFAULT 24
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 3. Bảng yêu cầu hỗ trợ kỹ thuật (Tickets)
CREATE TABLE tickets (
  id INT AUTO_INCREMENT PRIMARY KEY,
  ticket_code VARCHAR(24) NOT NULL UNIQUE,
  title VARCHAR(200) NOT NULL,
  description TEXT NOT NULL,
  category_id INT NOT NULL,
  priority ENUM('low', 'medium', 'high', 'urgent') NOT NULL DEFAULT 'medium',
  status ENUM('new', 'in_progress', 'resolved', 'closed') NOT NULL DEFAULT 'new',
  location VARCHAR(150) DEFAULT NULL,
  attachment_path VARCHAR(255) DEFAULT NULL,
  requester_id INT NOT NULL,
  assignee_id INT DEFAULT NULL,
  sla_due_at DATETIME DEFAULT NULL,
  resolved_at DATETIME DEFAULT NULL,
  resolution_note TEXT DEFAULT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_tickets_category FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE RESTRICT,
  CONSTRAINT fk_tickets_requester FOREIGN KEY (requester_id) REFERENCES users(id) ON DELETE RESTRICT,
  CONSTRAINT fk_tickets_assignee FOREIGN KEY (assignee_id) REFERENCES users(id) ON DELETE SET NULL,
  INDEX idx_tickets_status (status),
  INDEX idx_tickets_priority (priority),
  INDEX idx_tickets_category (category_id),
  INDEX idx_tickets_assignee (assignee_id),
  INDEX idx_tickets_requester (requester_id),
  INDEX idx_tickets_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 4. Bảng bình luận / trao đổi xử lý trên từng phiếu
CREATE TABLE ticket_comments (
  id INT AUTO_INCREMENT PRIMARY KEY,
  ticket_id INT NOT NULL,
  user_id INT NOT NULL,
  content TEXT NOT NULL,
  is_internal TINYINT(1) NOT NULL DEFAULT 0,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_comments_ticket FOREIGN KEY (ticket_id) REFERENCES tickets(id) ON DELETE CASCADE,
  CONSTRAINT fk_comments_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE RESTRICT,
  INDEX idx_comments_ticket (ticket_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 5. Bảng nhật ký thay đổi (phân công, chuyển trạng thái, đổi ưu tiên)
CREATE TABLE ticket_history (
  id INT AUTO_INCREMENT PRIMARY KEY,
  ticket_id INT NOT NULL,
  actor_id INT NOT NULL,
  action_type VARCHAR(50) NOT NULL,
  old_value VARCHAR(150) DEFAULT NULL,
  new_value VARCHAR(150) DEFAULT NULL,
  note VARCHAR(255) DEFAULT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_history_ticket FOREIGN KEY (ticket_id) REFERENCES tickets(id) ON DELETE CASCADE,
  CONSTRAINT fk_history_actor FOREIGN KEY (actor_id) REFERENCES users(id) ON DELETE RESTRICT,
  INDEX idx_history_ticket (ticket_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 6. Bảng nhật ký sao lưu & phục hồi hệ thống
CREATE TABLE backup_logs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  file_name VARCHAR(255) NOT NULL,
  backup_type ENUM('database', 'full_system') NOT NULL DEFAULT 'database',
  format VARCHAR(20) NOT NULL DEFAULT 'sql',
  size_bytes BIGINT NOT NULL DEFAULT 0,
  created_by INT DEFAULT NULL,
  status VARCHAR(32) NOT NULL DEFAULT 'completed',
  note VARCHAR(255) DEFAULT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_backup_creator FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- DỮ LIỆU THỬ NGHIỆM CHUẨN (SEED DATA) - IT HELPDESK SYSTEM
-- Tài khoản demo:
--   Admin      : admin@tvu.edu.vn     / Admin@123
--   KTV Mạng   : ktv.minh@tvu.edu.vn  / Tech@123
--   KTV PM/TK  : ktv.ha@tvu.edu.vn    / Tech@123
--   KTV P.Cứng : ktv.bao@tvu.edu.vn   / Tech@123
--   Sinh viên  : sv.an@st.tvu.edu.vn  / User@123
--   Giảng viên : gv.mai@tvu.edu.vn    / User@123
-- ============================================================================

SET NAMES utf8mb4;
SET CHARACTER SET utf8mb4;
USE it_helpdesk_db;
SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE backup_logs;
TRUNCATE TABLE ticket_history;
TRUNCATE TABLE ticket_comments;
TRUNCATE TABLE tickets;
TRUNCATE TABLE categories;
TRUNCATE TABLE users;
SET FOREIGN_KEY_CHECKS = 1;

-- 1. Người dùng
INSERT INTO users (id, full_name, email, password_hash, role, department, phone, is_active, created_at) VALUES (1, 'Nguyễn Văn Quản Trị', 'admin@tvu.edu.vn', 'scrypt$a1b2c3d4e5f60708090a0b0c0d0e0f11$f95a87497298226d8c5a6d3e259fed71728efa674d5bcb82154c7f2129c73345430d5cd646ca433180c4d0616c8bb453f2f37fd42447d015127f3b5b7b849006', 'admin', 'Trung tâm CNTT - TVU', '0294.3855.246', 1, '2026-05-01 08:00:00');
INSERT INTO users (id, full_name, email, password_hash, role, department, phone, is_active, created_at) VALUES (2, 'Trần Hoàng Minh', 'ktv.minh@tvu.edu.vn', 'scrypt$b1b2c3d4e5f60708090a0b0c0d0e0f22$3e0c736187c330c52d81fc161665813ac7527d95290541fd5eff60ea25e8f66eab2fcea5a4357e0100ea2e52846120b73bd60166e1e641c4c723e3415e1554f6', 'technician', 'Tổ Hạ tầng Mạng & Máy chủ', '0918.452.101', 1, '2026-05-01 08:10:00');
INSERT INTO users (id, full_name, email, password_hash, role, department, phone, is_active, created_at) VALUES (3, 'Lê Thị Thu Hà', 'ktv.ha@tvu.edu.vn', 'scrypt$c1b2c3d4e5f60708090a0b0c0d0e0f33$a4494f6a129ef3c7a71f5599a955e71d597210b38708eb2654d9134101e0056aa888378a126b6ae88bf4bc3f61c049662a2e79b2473a5ee899be6f12ac832883', 'technician', 'Tổ Phần mềm & Tài khoản', '0918.452.102', 1, '2026-05-01 08:15:00');
INSERT INTO users (id, full_name, email, password_hash, role, department, phone, is_active, created_at) VALUES (4, 'Phạm Quốc Bảo', 'ktv.bao@tvu.edu.vn', 'scrypt$d1b2c3d4e5f60708090a0b0c0d0e0f44$bd9d8b24bb436ac24cc4e2df1f15edcf8f23575f52d7b08e236c6de4c6a2abd2b81044b35bc714de3226c9b45e83209d3a809abb81a0cd120e1b7d4c74b2535b', 'technician', 'Tổ Phần cứng & Phòng máy', '0918.452.103', 1, '2026-05-01 08:20:00');
INSERT INTO users (id, full_name, email, password_hash, role, department, phone, is_active, created_at) VALUES (5, 'Nguyễn Minh An', 'sv.an@st.tvu.edu.vn', 'scrypt$e1b2c3d4e5f60708090a0b0c0d0e0f55$5b119126e77b058807dcb864e56e8b3586bd0ec30efd8d0b4cedfb87b368dfefa69a677f62ab10944b384cb0ef4a0a9c4937e038b2bf88f185a0b86ba9649082', 'user', 'Khoa Công nghệ thông tin', '0367.210.881', 1, '2026-05-02 09:00:00');
INSERT INTO users (id, full_name, email, password_hash, role, department, phone, is_active, created_at) VALUES (6, 'Võ Thị Ngọc Mai', 'gv.mai@tvu.edu.vn', 'scrypt$f1b2c3d4e5f60708090a0b0c0d0e0f66$371d8d7637eb33899a48bfb346dfb53e274eb4b190004ee17ac21551492b7da238f01a32ab9a79490fdd04856d423553b743aeb83a40819e7b6d0799bdb4d2bc', 'user', 'Khoa Kinh tế - Luật', '0939.612.405', 1, '2026-05-02 09:15:00');
INSERT INTO users (id, full_name, email, password_hash, role, department, phone, is_active, created_at) VALUES (7, 'Đặng Hữu Phúc', 'cb.phuc@tvu.edu.vn', 'scrypt$11b2c3d4e5f60708090a0b0c0d0e0f77$4f7a06246b20cc00b747f8ae266b02561a4a8a26ba93560513c69fdb9388b04bccd793d4898c094e10f52909fc5084044f8eeb0242a0a1ae835e5890539b600e', 'user', 'Phòng Đào tạo', '0987.334.912', 1, '2026-05-03 10:00:00');
INSERT INTO users (id, full_name, email, password_hash, role, department, phone, is_active, created_at) VALUES (8, 'Huỳnh Thanh Trúc', 'sv.truc@st.tvu.edu.vn', 'scrypt$21b2c3d4e5f60708090a0b0c0d0e0f88$14e924754270c70fe794e3b191ee74d7553f0dde2d05a360b94819481b8a8f2e7edef0fe4f5d4285285f2e2378ea02c2ff6ac3c74ab2de4cd859da2929b85339', 'user', 'Trường Kỹ thuật và Công nghệ', '0389.776.219', 1, '2026-05-04 14:20:00');

-- 2. Danh mục yêu cầu hỗ trợ
INSERT INTO categories (id, code, name, description, default_sla_hours) VALUES (1, 'software', 'Phần mềm', 'Sự cố hệ điều hành, ứng dụng văn phòng, phần mềm học tập, hệ thống LMS/ERP, cài đặt bản quyền.', 24);
INSERT INTO categories (id, code, name, description, default_sla_hours) VALUES (2, 'hardware', 'Phần cứng', 'Sự cố máy tính, màn hình, máy chiếu, máy in, thiết bị ngoại vi phòng học và phòng thực hành.', 16);
INSERT INTO categories (id, code, name, description, default_sla_hours) VALUES (3, 'network', 'Mạng', 'Sự cố Wi-Fi khuôn viên, mạng LAN phòng máy, kết nối Internet, VPN nội bộ và cổng mạng.', 8);
INSERT INTO categories (id, code, name, description, default_sla_hours) VALUES (4, 'account', 'Tài khoản', 'Cấp mới, khôi phục mật khẩu, mở khóa tài khoản Email TVU, cổng sinh viên, MS Teams và phân quyền.', 4);

-- 3. Yêu cầu hỗ trợ kỹ thuật (36 phiếu mẫu)
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (1, 'HT-202607-0001', 'Không kích hoạt được bản quyền Microsoft Office 365 trên máy giảng viên', 'Máy tính văn phòng hiển thị thông báo Product Activation Failed khi mở Word và PowerPoint để soạn bài giảng.', 1, 'medium', 'closed', 'Tòa nhà B1 - Phòng 204', NULL, 6, 3, '2026-07-06 09:30:00', '2026-07-05 15:10:00', 'Đã đăng nhập lại tài khoản Office 365 Education và kích hoạt thành công.', '2026-07-05 09:30:00', '2026-07-06 08:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (2, 'HT-202607-0002', 'Máy chiếu phòng học B2-301 bị nhòe màu và tự tắt sau 15 phút', 'Đèn báo TEMP nhấp nháy đỏ khi đang trình chiếu bài giảng lớp buổi sáng, cần kiểm tra quạt tản nhiệt và bóng đèn.', 2, 'high', 'closed', 'Tòa nhà B2 - Phòng 301', NULL, 6, 4, '2026-07-10 16:00:00', '2026-07-10 13:45:00', 'Vệ sinh lưới lọc bụi và thay quạt làm mát máy chiếu Epson, hoạt động ổn định.', '2026-07-10 08:00:00', '2026-07-11 09:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (3, 'HT-202607-0003', 'Mất kết nối mạng LAN toàn bộ dãy máy 2 phòng thực hành PM-03', '12 máy trạm dãy số 2 hiển thị biểu tượng Unidentified Network, không truy cập được máy chủ nộp bài thực hành.', 3, 'urgent', 'resolved', 'Khu C - Phòng máy PM-03', NULL, 5, 2, '2026-07-14 10:15:00', '2026-07-14 09:40:00', 'Thay dây patch cord uplink từ switch tầng 2 bị lỏng đầu bấm RJ45.', '2026-07-14 08:15:00', '2026-07-14 09:40:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (4, 'HT-202607-0004', 'Quên mật khẩu tài khoản cổng thông tin đào tạo và Email sinh viên', 'Em bị khóa tài khoản do nhập sai mật khẩu quá 5 lần khi đăng ký học phần học kỳ mới, nhờ hỗ trợ cấp lại.', 4, 'high', 'closed', 'Khoa CNTT - Khu 1', NULL, 8, 3, '2026-07-19 18:00:00', '2026-07-19 11:20:00', 'Đã xác minh MSSV, mở khóa tài khoản và gửi mật khẩu tạm qua SĐT đăng ký.', '2026-07-19 10:00:00', '2026-07-20 08:10:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (5, 'HT-202607-0005', 'Cài đặt môi trường Visual Studio Code và MySQL Workbench cho phòng lab', 'Đề nghị cài đặt bổ sung VS Code, Node.js và MySQL Workbench trên 30 máy phòng PM-05 phục vụ môn Lập trình Web.', 1, 'low', 'closed', 'Khu C - Phòng máy PM-05', NULL, 7, 3, '2026-07-28 14:00:00', '2026-07-27 16:30:00', 'Đã triển khai image đồng bộ qua mạng LAN cho 30/30 máy phòng PM-05.', '2026-07-25 14:00:00', '2026-07-28 08:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (6, 'HT-202608-0006', 'Máy in Canon LBP 2900 tại Phòng Đào tạo liên tục báo kẹt giấy', 'Mỗi khi in bảng điểm quá 5 trang thì giấy bị kẹt ở khay sấy, không thể tiếp tục in hồ sơ tốt nghiệp.', 2, 'high', 'closed', 'Tòa nhà A1 - Phòng Đào tạo', NULL, 7, 4, '2026-08-03 16:30:00', '2026-08-03 14:00:00', 'Thay rulo kéo giấy và bao lụa sấy, in thử 30 trang liên tục không lỗi.', '2026-08-03 08:30:00', '2026-08-04 08:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (7, 'HT-202608-0007', 'Sóng Wi-Fi TVU-Student khu vực thư viện tầng 3 rất yếu và hay rớt mạng', 'Sinh viên ngồi đọc sách và tra cứu tài liệu tại khu vực phía Đông tầng 3 thường xuyên bị ngắt kết nối Wi-Fi.', 3, 'medium', 'resolved', 'Thư viện Trung tâm - Tầng 3', NULL, 5, 2, '2026-08-09 10:00:00', '2026-08-08 16:50:00', 'Cấu hình lại kênh phát Access Point AP-LIB-03 và cân bằng tải băng tần 5GHz.', '2026-08-08 10:00:00', '2026-08-08 16:50:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (8, 'HT-202608-0008', 'Lỗi không xuất được file Excel danh sách sinh viên từ phần mềm quản lý điểm', 'Khi bấm nút Xuất Excel, phần mềm hiện lỗi Runtime Error 429 ActiveX component can\'t create object.', 1, 'high', 'closed', 'Tòa nhà A1 - Phòng Đào tạo', NULL, 7, 3, '2026-08-12 17:00:00', '2026-08-12 15:15:00', 'Cài đặt lại Microsoft Access Database Engine 64-bit và cập nhật bản vá ứng dụng.', '2026-08-12 09:00:00', '2026-08-13 08:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (9, 'HT-202608-0009', 'Cấp quyền truy cập thư mục dùng chung NAS cho giảng viên mới', 'Nhờ cấp quyền đọc/ghi vào thư mục chia sẻ Khoa Kinh tế - Luật trên máy chủ lưu trữ nội bộ.', 4, 'low', 'closed', 'Tòa nhà B1 - Văn phòng Khoa KT-L', NULL, 6, 3, '2026-08-20 11:00:00', '2026-08-18 14:20:00', 'Đã thêm tài khoản vào nhóm AD_Khoa_KTL và kiểm tra kết nối SMB thành công.', '2026-08-17 11:00:00', '2026-08-19 08:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (10, 'HT-202608-0010', 'Máy tính bàn số 08 phòng PM-01 không lên nguồn khi bấm nút mở', 'Đã kiểm tra ổ cắm điện và dây nguồn vẫn có điện nhưng thùng máy hoàn toàn không có tín hiệu đèn hoặc quạt quay.', 2, 'medium', 'resolved', 'Khu C - Phòng máy PM-01', NULL, 8, 4, '2026-08-23 09:00:00', '2026-08-22 15:30:00', 'Nguồn PSU 450W bị cháy cầu chì, đã thay bộ nguồn dự phòng mới.', '2026-08-22 09:00:00', '2026-08-22 15:30:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (11, 'HT-202608-0011', 'Không kết nối được VPN nội bộ từ nhà để nhập điểm học kỳ hè', 'Phần mềm FortiClient báo lỗi Credential or SSL VPN configuration is wrong (-7200) dù mật khẩu email vẫn đúng.', 3, 'medium', 'closed', 'Làm việc từ xa (VPN)', NULL, 6, 2, '2026-08-29 19:00:00', '2026-08-29 09:15:00', 'Cập nhật chứng chỉ SSL mới và kích hoạt lại nhóm SSL-VPN cho tài khoản giảng viên.', '2026-08-28 19:00:00', '2026-08-29 14:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (12, 'HT-202609-0012', 'Hệ thống E-Learning Moodle báo lỗi 502 Bad Gateway trong giờ thi trực tuyến', 'Khoảng 120 sinh viên đăng nhập làm bài kiểm tra trắc nghiệm cùng lúc thì trang bị treo và trả về lỗi 502.', 1, 'urgent', 'closed', 'Trung tâm Dữ liệu - LMS', NULL, 6, 2, '2026-09-04 10:05:00', '2026-09-04 09:10:00', 'Tăng số tiến trình PHP-FPM max_children và khởi động lại Nginx reverse proxy.', '2026-09-04 08:05:00', '2026-09-04 12:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (13, 'HT-202609-0013', 'Tài khoản Microsoft Teams của lớp DX23TT chưa được đồng bộ vào nhóm học phần', 'Danh sách sinh viên lớp mới nhập học chưa thấy hiển thị kênh môn Cơ sở dữ liệu trên MS Teams.', 4, 'medium', 'resolved', 'Khoa CNTT', NULL, 5, 3, '2026-09-10 10:30:00', '2026-09-09 16:40:00', 'Đã chạy tiến trình đồng bộ Azure AD / School Data Sync cho học kỳ 1.', '2026-09-09 10:30:00', '2026-09-09 16:40:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (14, 'HT-202609-0014', 'Loa hội trường D5 bị rè và micro không dây mất tín hiệu liên tục', 'Chuẩn bị tổ chức hội thảo khoa học sinh viên vào sáng mai nhưng hệ thống âm thanh micro số 2 bị nhiễu sóng nặng.', 2, 'urgent', 'closed', 'Hội trường D5', NULL, 7, 4, '2026-09-15 15:30:00', '2026-09-15 14:45:00', 'Đổi tần số sóng UHF cho bộ thu micro và thay cáp tín hiệu Canon bị đứt ngầm.', '2026-09-15 13:30:00', '2026-09-16 09:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (15, 'HT-202609-0015', 'Không truy cập được máy chủ Git nội bộ qua cổng SSH 22', 'Từ mạng Wi-Fi giảng đường, lệnh git push qua SSH bị timeout, nghi ngờ firewall chặn cổng 22.', 3, 'low', 'resolved', 'Giảng đường B3', NULL, 5, 2, '2026-09-23 15:00:00', '2026-09-21 11:20:00', 'Mở policy outbound port 22 đến dải IP máy chủ GitLab nội bộ cho VLAN sinh viên.', '2026-09-20 15:00:00', '2026-09-21 11:20:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (16, 'HT-202609-0016', 'Phần mềm SPSS trên phòng máy thống kê báo hết hạn giấy phép', 'Toàn bộ 25 máy phòng thực hành Kinh tế báo License has expired khi khởi động SPSS 26.', 1, 'high', 'resolved', 'Khu B - Phòng máy KT-02', NULL, 6, 3, '2026-09-25 16:00:00', '2026-09-25 14:10:00', 'Cập nhật license server mới và gia hạn tệp lservrc cho toàn phòng máy.', '2026-09-25 08:00:00', '2026-09-25 14:10:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (17, 'HT-202609-0017', 'Bàn phím và chuột máy số 14 phòng PM-02 bị liệt nhiều phím', 'Phím Enter, Space và nút cuộn chuột không hoạt động, ảnh hưởng sinh viên thực hành lập trình.', 2, 'low', 'closed', 'Khu C - Phòng máy PM-02', NULL, 8, 4, '2026-09-30 10:00:00', '2026-09-29 09:00:00', 'Đã thay mới bộ bàn phím và chuột quang USB từ kho dự phòng.', '2026-09-27 10:00:00', '2026-09-29 14:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (18, 'HT-202610-0018', 'Hộp thư Email giảng viên không gửi được tệp đính kèm quá 10MB', 'Khi gửi báo cáo nghiệm thu đề tài dung lượng 14MB, hệ thống mail báo vượt quá giới hạn kích thước thư.', 4, 'medium', 'resolved', 'Tòa nhà B1 - Phòng 108', NULL, 6, 3, '2026-10-05 09:00:00', '2026-10-04 14:30:00', 'Nâng hạn mức đính kèm lên 25MB và hướng dẫn chia sẻ qua OneDrive TVU.', '2026-10-04 09:00:00', '2026-10-04 14:30:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (19, 'HT-202610-0019', 'Cáp mạng âm tường phòng làm việc bộ môn Mạng bị đứt tín hiệu', 'Ổ cắm mạng số 3 tại bàn trưởng bộ môn không sáng đèn Link trên card mạng máy tính.', 3, 'high', 'resolved', 'Tòa nhà C2 - Văn phòng Bộ môn', NULL, 7, 2, '2026-10-10 16:30:00', '2026-10-10 14:00:00', 'Bấm lại hạt mạng âm tường nhân RJ45 Cat6 và đo thông mạch đạt chuẩn Gigabit.', '2026-10-10 08:30:00', '2026-10-10 14:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (20, 'HT-202610-0020', 'Windows 11 trên máy trạm phòng đồ họa liên tục xuất hiện màn hình xanh BSOD', 'Máy trạm số 05 báo lỗi MEMORY_MANAGEMENT khi mở AutoCAD và Blender.', 2, 'high', 'resolved', 'Khu C - Phòng Đồ họa', NULL, 8, 4, '2026-10-15 17:00:00', '2026-10-15 15:20:00', 'Kiểm tra MemTest86 phát hiện 1 thanh RAM 8GB lỗi, đã thay thế thanh RAM mới.', '2026-10-15 09:00:00', '2026-10-15 15:20:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (21, 'HT-202610-0021', 'Cập nhật chứng chỉ số chữ ký điện tử cho phần mềm văn bản điều hành', 'USB Token ký số của Phòng Đào tạo không nhận trình điều khiển mới trên trình duyệt Chrome.', 1, 'high', 'resolved', 'Tòa nhà A1 - Phòng Đào tạo', NULL, 7, 3, '2026-10-20 15:30:00', '2026-10-20 11:45:00', 'Cài đặt bản cập nhật VNPT-CA Token Manager v4.2 và extension ký số mới.', '2026-10-20 07:30:00', '2026-10-20 11:45:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (22, 'HT-202610-0022', 'Tài khoản sinh viên bị trùng thông tin xác thực hai lớp MFA', 'Em vừa đổi điện thoại mới nên không còn mã Microsoft Authenticator để đăng nhập email trường.', 4, 'high', 'resolved', 'Khoa CNTT', NULL, 5, 3, '2026-10-24 16:00:00', '2026-10-24 10:25:00', 'Đã đặt lại cấu hình MFA trên Azure Entra ID để sinh viên quét mã QR thiết bị mới.', '2026-10-24 08:00:00', '2026-10-24 10:25:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (23, 'HT-202610-0023', 'Mất kết nối Internet tại khu vực giảng đường B4 sau sự cố cúp điện', 'Sau khi có điện trở lại, toàn bộ Wi-Fi và mạng dây tầng 1, tầng 2 tòa nhà B4 không vào được mạng.', 3, 'urgent', 'resolved', 'Tòa nhà B4 - Tầng 1 & 2', NULL, 6, 2, '2026-10-28 10:30:00', '2026-10-28 09:55:00', 'Khởi động lại Core Switch tòa B4 và thay bộ lưu điện UPS tủ rack bị kiệt ắc quy.', '2026-10-28 08:30:00', '2026-10-28 09:55:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (24, 'HT-202611-0024', 'Cài đặt phần mềm phòng chống virus tập trung cho 10 máy văn phòng mới', 'Phòng vừa tiếp nhận 10 bộ máy tính mới, cần cài đặt Kaspersky Endpoint Security theo chuẩn nhà trường.', 1, 'medium', 'resolved', 'Tòa nhà A2 - Phòng Hành chính', NULL, 7, 3, '2026-11-05 10:00:00', '2026-11-04 16:00:00', 'Đã cài agent quản trị tập trung và quét toàn hệ thống trên 10/10 máy.', '2026-11-04 10:00:00', '2026-11-04 16:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (25, 'HT-202611-0025', 'Màn hình máy tính phòng thực hành PM-04 xuất hiện sọc dọc màu xanh', 'Màn hình Dell 24 inch vị trí máy số 11 bị sọc đứng chiếm 1/3 màn hình gây khó quan sát mã nguồn.', 2, 'medium', 'resolved', 'Khu C - Phòng máy PM-04', NULL, 5, 4, '2026-11-10 08:30:00', '2026-11-09 15:40:00', 'Lỗi tấm nền LCD, đã xuất màn hình dự phòng thay thế và lập phiếu bảo hành.', '2026-11-09 08:30:00', '2026-11-09 15:40:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (26, 'HT-202611-0026', 'Mở tài khoản truy cập máy chủ thực hành MySQL cho sinh viên làm đồ án', 'Nhóm sinh viên thực tập đồ án cơ sở ngành đề nghị cấp 01 tài khoản database riêng trên máy chủ thực hành.', 4, 'medium', 'resolved', 'Khoa CNTT', NULL, 8, 3, '2026-11-15 14:00:00', '2026-11-14 16:30:00', 'Đã tạo schema và cấp quyền user riêng trên MySQL Lab Server.', '2026-11-14 14:00:00', '2026-11-14 16:30:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (27, 'HT-202611-0027', 'Tốc độ tải trang web nội bộ chậm bất thường vào khung giờ 8h–10h sáng', 'Các phòng ban phản ánh hệ thống quản lý văn bản phản hồi mất hơn 15 giây trong khung giờ cao điểm.', 3, 'high', 'resolved', 'Trung tâm Dữ liệu', NULL, 7, 2, '2026-11-19 17:00:00', '2026-11-19 15:00:00', 'Phát hiện 1 máy nhiễm mã độc quét cổng chiếm băng thông, đã cô lập VLAN và xử lý sạch.', '2026-11-19 09:00:00', '2026-11-19 15:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (28, 'HT-202611-0028', 'Lỗi không đồng bộ thời khóa biểu lên ứng dụng di động TVU Mobile', 'Lịch học phòng thực hành mới điều chỉnh đã cập nhật trên web nhưng trên app di động vẫn hiện phòng cũ.', 1, 'medium', 'resolved', 'Phòng Đào tạo', NULL, 5, 3, '2026-11-24 11:00:00', '2026-11-23 16:20:00', 'Xóa cache Redis API thời khóa biểu và kích hoạt lại cronjob đồng bộ mỗi 30 phút.', '2026-11-23 11:00:00', '2026-11-23 16:20:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (29, 'HT-202611-0029', 'Nâng cấp ổ cứng SSD cho 05 máy tính xử lý số liệu phòng Thí nghiệm', 'Ổ cứng HDD cũ đọc ghi chậm khiến phần mềm MATLAB khởi động mất gần 4 phút, đề nghị thay SSD 512GB.', 2, 'low', 'in_progress', 'Tòa nhà C1 - Phòng Thí nghiệm 02', NULL, 6, 4, '2026-12-03 14:00:00', NULL, NULL, '2026-11-28 14:00:00', '2026-12-01 09:30:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (30, 'HT-202611-0030', 'Cấu hình lại bộ phát Wi-Fi khu vực Ký túc xá dãy B tầng 4', 'Sinh viên báo không nhận được địa chỉ IP (DHCP failed) khi kết nối vào Wi-Fi KTX_B4 vào buổi tối.', 3, 'high', 'in_progress', 'Ký túc xá - Dãy B Tầng 4', NULL, 8, 2, '2026-12-02 18:00:00', NULL, NULL, '2026-11-30 10:00:00', '2026-12-01 15:20:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (31, 'HT-202612-0031', 'Lỗi không mở được phần mềm kế toán MISA sau khi cập nhật Windows', 'Sau bản vá bảo mật Windows sáng nay, dịch vụ SQL Server của MISA không tự khởi động được và báo lỗi kết nối.', 1, 'urgent', 'in_progress', 'Tòa nhà A1 - Phòng Tài chính Kế toán', NULL, 7, 3, '2026-12-02 10:00:00', NULL, NULL, '2026-12-01 08:00:00', '2026-12-01 09:15:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (32, 'HT-202612-0032', 'Máy quét tài liệu HP ScanJet tại bộ phận Một cửa không nhận lệnh scan', 'Cắm cáp USB máy tính báo Unknown USB Device, cần xử lý gấp để số hóa hồ sơ sinh viên.', 2, 'high', 'in_progress', 'Tòa nhà A1 - Bộ phận Một cửa', NULL, 7, 4, '2026-12-02 16:30:00', NULL, NULL, '2026-12-01 08:30:00', '2026-12-01 10:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (33, 'HT-202612-0033', 'Yêu cầu cấp lại mật khẩu tài khoản giảng viên trên hệ thống quản lý đồ án', 'Tài khoản không đăng nhập được vào cổng chấm đồ án trực tuyến, đã thử chức năng quên mật khẩu nhưng chưa nhận được mail.', 4, 'urgent', 'new', 'Khoa Công nghệ thông tin', NULL, 6, NULL, '2026-12-02 09:30:00', NULL, NULL, '2026-12-02 07:30:00', '2026-12-02 07:30:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (34, 'HT-202612-0034', 'Mất tín hiệu HDMI máy chiếu phòng bảo vệ đồ án B1-402', 'Cắm laptop vào cổng HDMI trên bục giảng không lên hình, chỉ hiện No Signal trên màn chiếu.', 2, 'high', 'new', 'Tòa nhà B1 - Phòng 402', NULL, 5, NULL, '2026-12-02 15:45:00', NULL, NULL, '2026-12-02 07:45:00', '2026-12-02 07:45:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (35, 'HT-202612-0035', 'Không kết nối được mạng Wi-Fi Eduroam trên laptop cài Ubuntu', 'Laptop sinh viên cài Ubuntu 24.04 không xác thực được chứng chỉ PEAP/MSCHAPv2 của mạng Eduroam trường.', 3, 'medium', 'new', 'Khu C - Giảng đường C3', NULL, 8, NULL, '2026-12-03 08:00:00', NULL, NULL, '2026-12-02 08:00:00', '2026-12-02 08:00:00');
INSERT INTO tickets (id, ticket_code, title, description, category_id, priority, status, location, attachment_path, requester_id, assignee_id, sla_due_at, resolved_at, resolution_note, created_at, updated_at) VALUES (36, 'HT-202612-0036', 'Cài đặt bộ công cụ Node.js 22 và Angular CLI cho máy chủ thực hành', 'Phục vụ sinh viên triển khai demo đồ án môn Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật.', 1, 'low', 'new', 'Khu C - Phòng máy PM-06', NULL, 5, NULL, '2026-12-05 08:10:00', NULL, NULL, '2026-12-02 08:10:00', '2026-12-02 08:10:00');

-- 4. Bình luận trao đổi
INSERT INTO ticket_comments (id, ticket_id, user_id, content, is_internal, created_at) VALUES (1, 31, 7, 'Phòng đang cần chốt chứng từ thanh toán cuối tháng, mong bộ phận IT hỗ trợ sớm trong sáng nay.', 0, '2026-12-01 08:15:00');
INSERT INTO ticket_comments (id, ticket_id, user_id, content, is_internal, created_at) VALUES (2, 31, 3, 'Đã tiếp nhận và kiểm tra qua Ultraviewer, nguyên nhân do service SQL Server bị dừng sau Windows Update. Đang cấu hình lại quyền dịch vụ.', 0, '2026-12-01 09:20:00');
INSERT INTO ticket_comments (id, ticket_id, user_id, content, is_internal, created_at) VALUES (3, 30, 2, 'Kiểm tra log DHCP cho thấy pool IP VLAN KTX_B4 đạt 98% vào khung 20h-22h, đang lên phương án mở rộng subnet /22.', 1, '2026-12-01 15:25:00');
INSERT INTO ticket_comments (id, ticket_id, user_id, content, is_internal, created_at) VALUES (4, 32, 4, 'Đã cử kỹ thuật xuống kiểm tra trực tiếp cổng USB và dây cáp tín hiệu máy scan.', 0, '2026-12-01 10:05:00');
INSERT INTO ticket_comments (id, ticket_id, user_id, content, is_internal, created_at) VALUES (5, 12, 2, 'Đã nâng max_children lên 120 và theo dõi tải CPU duy trì ổn định dưới 45% đến hết ca thi.', 0, '2026-09-04 09:15:00');

-- 5. Nhật ký lịch sử thay đổi
INSERT INTO ticket_history (id, ticket_id, actor_id, action_type, old_value, new_value, note, created_at) VALUES (1, 31, 7, 'created', NULL, 'new', 'Người dùng gửi yêu cầu hỗ trợ mới', '2026-12-01 08:00:00');
INSERT INTO ticket_history (id, ticket_id, actor_id, action_type, old_value, new_value, note, created_at) VALUES (2, 31, 1, 'assigned', 'Chưa phân công', 'Lê Thị Thu Hà', 'Phân công kỹ thuật viên tổ Phần mềm xử lý khẩn cấp', '2026-12-01 08:10:00');
INSERT INTO ticket_history (id, ticket_id, actor_id, action_type, old_value, new_value, note, created_at) VALUES (3, 31, 3, 'status_changed', 'new', 'in_progress', 'Kỹ thuật viên bắt đầu kiểm tra dịch vụ SQL Server', '2026-12-01 09:15:00');
INSERT INTO ticket_history (id, ticket_id, actor_id, action_type, old_value, new_value, note, created_at) VALUES (4, 30, 1, 'assigned', 'Chưa phân công', 'Trần Hoàng Minh', 'Phân công kỹ thuật viên Hạ tầng Mạng', '2026-11-30 11:00:00');
INSERT INTO ticket_history (id, ticket_id, actor_id, action_type, old_value, new_value, note, created_at) VALUES (5, 30, 2, 'status_changed', 'new', 'in_progress', 'Đang phân tích log DHCP và mở rộng dải IP', '2026-12-01 15:20:00');
INSERT INTO ticket_history (id, ticket_id, actor_id, action_type, old_value, new_value, note, created_at) VALUES (6, 33, 6, 'created', NULL, 'new', 'Người dùng gửi yêu cầu hỗ trợ mới', '2026-12-02 07:30:00');
INSERT INTO ticket_history (id, ticket_id, actor_id, action_type, old_value, new_value, note, created_at) VALUES (7, 34, 5, 'created', NULL, 'new', 'Người dùng gửi yêu cầu hỗ trợ mới', '2026-12-02 07:45:00');
