"""
Nội dung CHƯƠNG 3 (Hiện thực hóa nghiên cứu), CHƯƠNG 4 (Kết quả nghiên cứu),
CHƯƠNG 5 (Kết luận và Hướng phát triển), DANH MỤC TÀI LIỆU THAM KHẢO (IEEE)
và PHỤ LỤC (kèm Link GitHub Repository ở trang cuối) cho Đề tài 1.
"""

from pathlib import Path
from typing import Dict

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt

from thesis.docx_helpers import (
    add_body,
    add_bullet,
    add_chapter_heading,
    add_code_block,
    add_figure,
    add_h2,
    add_h3,
    add_styled_table,
)

GITHUB_URL = "https://github.com/[tai-khoan-github]/csn-[malop]-[hotenkhongdau]-hotrokythuat"


def build_ch3_ch4_ch5_and_appendix(doc: Document, fig_dir: Path, scr_dir: Path, stats: Dict) -> None:
    # =========================================================================
    # CHƯƠNG 3. HIỆN THỰC HÓA NGHIÊN CỨU
    # =========================================================================
    add_chapter_heading(doc, "CHƯƠNG 3. HIỆN THỰC HÓA NGHIÊN CỨU", page_break_before=True)

    add_h2(doc, "3.1. Mô tả bài toán và phân tích yêu cầu hệ thống")
    add_body(
        doc,
        "Hệ thống Website quản lý yêu cầu hỗ trợ kỹ thuật (TVU IT Helpdesk) được xây dựng nhằm tin học hóa toàn bộ "
        "quy trình tiếp nhận, phân loại, phân công xử lý, theo dõi trạng thái, thống kê báo cáo và sao lưu – phục hồi "
        "cho bộ phận hỗ trợ kỹ thuật tại đơn vị. Căn cứ yêu cầu thực tế của Đề tài 1, hệ thống xác định rõ 3 nhóm tác "
        "nhân sử dụng gồm: Người dùng cuối (Sinh viên, Giảng viên, Cán bộ), Kỹ thuật viên (Technician) và Quản trị viên "
        "(Admin)."
    )

    add_h3(doc, "3.1.1. Yêu cầu chức năng")
    add_styled_table(
        doc,
        caption="Bảng 3.1. Danh mục yêu cầu chức năng của hệ thống TVU IT Helpdesk",
        headers=["Mã YC", "Nhóm chức năng", "Mô tả chi tiết yêu cầu nghiệp vụ"],
        rows=[
            ["FR-01", "Xác thực & Tài khoản", "Đăng nhập, đăng ký người dùng mới, duy trì phiên làm việc JWT, đổi vai trò và khóa/mở khóa tài khoản (Admin)."],
            ["FR-02", "Gửi yêu cầu hỗ trợ", "Người dùng tạo phiếu báo sự cố gồm tiêu đề, mô tả, vị trí/phòng ban, chọn danh mục, mức ưu tiên và tải ảnh đính kèm (tối đa 5MB)."],
            ["FR-03", "Phân loại yêu cầu", "Hỗ trợ 4 danh mục chuẩn: Phần mềm, Phần cứng, Mạng và Tài khoản; hiển thị nhãn màu phân biệt trực quan."],
            ["FR-04", "Quản lý mức ưu tiên & SLA", "Quản lý 4 mức: Thấp (72h), Trung bình (24h), Cao (8h), Khẩn cấp (2h); tự động tính hạn SLA khi tạo hoặc điều chỉnh ưu tiên."],
            ["FR-05", "Phân công xử lý", "Quản trị viên hoặc điều phối viên phân công kỹ thuật viên phụ trách kèm hiển thị số phiếu đang mở của từng KTV."],
            ["FR-06", "Cập nhật trạng thái", "Quản lý luồng trạng thái Tiếp nhận → Đang xử lý → Hoàn thành → Đã đóng kèm ghi chú kết quả khắc phục và tự ghi thời điểm hoàn thành."],
            ["FR-07", "Trao đổi & Nhật ký", "Cho phép bình luận hai chiều giữa người gửi và KTV, hỗ trợ ghi chú nội bộ và lưu tự động toàn bộ nhật ký thay đổi (Audit Trail)."],
            ["FR-08", "Tìm kiếm & Lọc đa tiêu chí", "Tìm kiếm theo mã phiếu, tiêu đề, mô tả, vị trí, người gửi; lọc đồng thời theo loại, trạng thái, ưu tiên, người phụ trách, từ ngày – đến ngày; xuất CSV."],
            ["FR-09", "Thống kê tổng quan", "Dashboard hiển thị KPI, tỷ lệ hoàn thành, thời gian xử lý trung bình, tỷ lệ đạt SLA, biểu đồ theo loại, trạng thái, mức ưu tiên, xu hướng theo tháng và hiệu suất KTV."],
            ["FR-10", "Sao lưu & Phục hồi", "Tạo bản sao lưu CSDL (.sql/.json) và toàn hệ thống, tải xuống, phục hồi 1-click trên web và tự động hóa qua PowerShell kiểm tra SHA-256."],
        ],
        col_widths_cm=[1.8, 4.1, 10.6],
        font_size=10.5,
    )

    add_h3(doc, "3.1.2. Yêu cầu phi chức năng và ma trận phân quyền RBAC")
    add_bullet(
        doc,
        "Hiệu năng và khả năng phản hồi: ",
        "Thời gian phản hồi API trung bình dưới 100 ms trong mạng nội bộ; giao diện Angular SPA biên dịch gọn nhẹ "
        "(kích thước tải ban đầu khoảng 100 kB sau nén), hiển thị tương thích tốt trên cả máy tính và thiết bị di động."
    )
    add_bullet(
        doc,
        "Bảo mật và toàn vẹn dữ liệu: ",
        "Mật khẩu băm bằng scrypt có muối riêng; truy vấn SQL tham số hóa chống SQL Injection; kiểm tra phân quyền "
        "nghiêm ngặt theo Ma trận RBAC (Bảng 3.2) ở cả hai tầng Frontend và Backend."
    )
    add_bullet(
        doc,
        "Tính dễ cài đặt và bảo trì: ",
        "Cấu trúc mã nguồn tách bạch theo mô-đun; cung cấp đồng thời kịch bản cài đặt nhanh trên Windows (`install_and_run.ps1`) "
        "và cấu hình đóng gói Docker Compose (`docker/docker-compose.yml`)."
    )
    add_styled_table(
        doc,
        caption="Bảng 3.2. Ma trận phân quyền truy cập theo vai trò (RBAC Matrix)",
        headers=["Chức năng hệ thống", "Người dùng (User)", "Kỹ thuật viên (Tech)", "Quản trị viên (Admin)"],
        rows=[
            ["Gửi yêu cầu hỗ trợ mới & đính kèm ảnh", "Có", "Có", "Có"],
            ["Xem danh sách & chi tiết yêu cầu", "Chỉ phiếu của mình", "Tất cả phiếu", "Tất cả phiếu"],
            ["Bình luận công khai trên phiếu", "Chỉ phiếu của mình", "Có", "Có"],
            ["Ghi chú nội bộ kỹ thuật viên", "Không", "Có", "Có"],
            ["Phân công người phụ trách & đổi mức ưu tiên", "Không", "Có", "Có"],
            ["Cập nhật trạng thái (Đang xử lý / Hoàn thành)", "Không", "Có", "Có"],
            ["Xem thống kê Dashboard & Xuất CSV", "Dữ liệu cá nhân", "Toàn hệ thống", "Toàn hệ thống"],
            ["Xóa yêu cầu hỗ trợ", "Không", "Không", "Có"],
            ["Quản lý người dùng & phân quyền tài khoản", "Không", "Không", "Có"],
            ["Sao lưu & Phục hồi Website, CSDL", "Không", "Không", "Có"],
        ],
        col_widths_cm=[6.7, 3.2, 3.3, 3.3],
        font_size=10.5,
    )

    add_h2(doc, "3.2. Thiết kế mô hình chức năng và kiến trúc hệ thống")
    add_body(
        doc,
        "Dựa trên danh mục yêu cầu ở Mục 3.1, Hình 3.1 mô tả Sơ đồ Use Case tổng thể thể hiện đầy đủ mối quan hệ tương "
        "tác giữa ba tác nhân (Người dùng, Kỹ thuật viên, Quản trị viên) với 10 nhóm ca sử dụng chính của hệ thống."
    )
    add_figure(
        doc,
        fig_dir / "fig_3_1_usecase.png",
        "Hình 3.1. Sơ đồ Use Case tổng thể hệ thống quản lý yêu cầu hỗ trợ kỹ thuật",
        width_cm=15.4,
    )

    add_h3(doc, "3.2.1. Đặc tả chi tiết các Use Case trọng tâm")
    add_body(
        doc,
        "Nhằm làm rõ đầu vào, tiền điều kiện, luồng sự kiện chính và xử lý ngoại lệ trước khi chuyển sang giai đoạn "
        "thiết kế cơ sở dữ liệu và lập trình, bốn ca sử dụng cốt lõi của hệ thống được đặc tả chi tiết như sau:"
    )
    add_bullet(
        doc,
        "UC02 & UC03 — Gửi yêu cầu hỗ trợ mới và phân loại sự cố: ",
        "Tác nhân: Người dùng (Sinh viên/Giảng viên/Cán bộ), Kỹ thuật viên, Quản trị viên. Tiền điều kiện: Đã đăng nhập "
        "và sở hữu JWT hợp lệ. Luồng chính: (1) Người dùng mở trang Tạo yêu cầu mới (`/tickets/new`); (2) Nhập tiêu đề, "
        "chọn 1 trong 4 danh mục chuẩn (Phần mềm, Phần cứng, Mạng, Tài khoản), chọn mức độ ưu tiên (Thấp/Trung bình/Cao/"
        "Khẩn cấp), vị trí phòng máy, mô tả chi tiết và tùy chọn đính kèm ảnh chụp lỗi (≤ 5MB); (3) Hệ thống kiểm tra hợp "
        "lệ dữ liệu, tự động sinh mã phiếu `HT-YYYYMM-XXXX`, tính hạn SLA tương ứng, lưu vào bảng `tickets` ở trạng thái "
        "`new` và ghi bản ghi khởi tạo vào `ticket_history`. Luồng ngoại lệ: Nếu thiếu tiêu đề/mô tả hoặc tệp vượt quá "
        "5MB, máy chủ trả về mã HTTP 400 kèm thông báo lỗi cụ thể trên giao diện."
    )
    add_bullet(
        doc,
        "UC06 & UC07 — Phân công kỹ thuật viên và cập nhật trạng thái xử lý: ",
        "Tác nhân: Quản trị viên, Kỹ thuật viên. Tiền điều kiện: Tài khoản có vai trò `admin` hoặc `technician`. "
        "Luồng chính: (1) Mở chi tiết phiếu (`/tickets/:id`); (2) Chọn kỹ thuật viên từ danh sách có hiển thị số phiếu "
        "đang mở của từng người và lưu phân công (`PATCH /api/tickets/:id/assign`); (3) Chuyển trạng thái sang `in_progress` "
        "khi bắt đầu khắc phục, trao đổi tiến độ qua khung bình luận công khai hoặc ghi chú nội bộ; (4) Khi khắc phục xong, "
        "nhập biên bản giải pháp (`resolution_note`) và chuyển trạng thái sang `resolved`, hệ thống tự động ghi thời điểm "
        "`resolved_at` và đối chiếu tuân thủ SLA. Luồng ngoại lệ: Tài khoản vai trò `user` cố gọi API sẽ bị chặn ngay bằng "
        "mã HTTP 403 Forbidden."
    )
    add_bullet(
        doc,
        "UC05 & UC08 — Tìm kiếm đa tiêu chí, xuất báo cáo và thống kê tổng quan: ",
        "Tác nhân: Tất cả người dùng đã đăng nhập (dữ liệu tự động giới hạn theo phạm vi vai trò). Luồng chính: Người dùng "
        "nhập từ khóa (mã phiếu, tiêu đề, phòng ban, người gửi) kết hợp đồng thời các bộ lọc danh mục, trạng thái, mức ưu "
        "tiên, người phụ trách và khoảng thời gian Từ ngày – Đến ngày; hệ thống truy vấn có chỉ mục trên MySQL và cho phép "
        "tải ngay tệp CSV chuẩn UTF-8 BOM mở trực tiếp trên Microsoft Excel. Tại trang Dashboard (`/dashboard`), API "
        "`/api/stats/overview` tổng hợp KPI, tỷ lệ hoàn thành, thời gian xử lý trung bình, tỷ lệ đạt SLA và biểu đồ theo "
        "loại, trạng thái, tháng và hiệu suất kỹ thuật viên."
    )
    add_bullet(
        doc,
        "UC10 — Sao lưu và phục hồi Website, Cơ sở dữ liệu: ",
        "Tác nhân: Quản trị viên (`admin`). Luồng chính: (1) Admin truy cập trang Sao lưu & Phục hồi (`/backup`), xem "
        "trạng thái engine CSDL hiện hành (MySQL 8.0), số phiếu và danh sách lịch sử sao lưu; (2) Chọn phạm vi (CSDL hoặc "
        "Toàn hệ thống Website & CSDL), nhập ghi chú và nhấn tạo sao lưu; (3) Máy chủ xuất đồng thời tệp `.sql` chuẩn "
        "MySQL (`SET NAMES utf8mb4`) và tệp `.json` snapshot, lưu lịch sử vào `backup_logs`; (4) Khi cần phục hồi, Admin "
        "chọn bản sao lưu trên máy chủ hoặc tải lên tệp `.json` ngoại tuyến, xác nhận khôi phục để hệ thống tự tắt khóa "
        "ngoại tạm thời, nạp sạch toàn bộ 5 bảng theo thứ tự phụ thuộc và bật lại ràng buộc toàn vẹn."
    )

    add_h3(doc, "3.2.2. Kiến trúc hệ thống 3 tầng")
    add_body(
        doc,
        "Về kiến trúc phần mềm, hệ thống được tổ chức theo mô hình 3 tầng tách biệt (Three-Tier Architecture) như minh "
        "họa tại Hình 3.2: Tầng trình diễn (Angular 19 SPA) đảm nhiệm giao diện đáp ứng, định tuyến và trực quan hóa "
        "biểu đồ; Tầng nghiệp vụ (Node.js + Express.js RESTful API) đảm nhiệm xác thực JWT, kiểm soát RBAC, tính hạn "
        "SLA, xử lý tệp tải lên, tổng hợp thống kê và dịch vụ sao lưu; Tầng dữ liệu (MySQL 8.0 InnoDB cùng lớp tương "
        "thích SQLite dự phòng cho kiểm thử nhanh) lưu trữ bền vững dữ liệu nghiệp vụ và tệp sao lưu."
    )
    add_figure(
        doc,
        fig_dir / "fig_3_2_architecture.png",
        "Hình 3.2. Sơ đồ kiến trúc 3 tầng (Angular 19 – Node.js/Express.js – MySQL 8.0)",
        width_cm=15.4,
    )

    add_h2(doc, "3.3. Thiết kế quy trình xử lý, trạng thái và cam kết SLA")
    add_body(
        doc,
        "Để làm rõ trình tự trao đổi thông điệp giữa các thành phần khi một yêu cầu hỗ trợ đi từ lúc phát sinh đến khi "
        "được khắc phục hoàn toàn, Hình 3.4 trình bày Biểu đồ tuần tự (Sequence Diagram) cho luồng nghiệp vụ trọng tâm. "
        "Mọi thay đổi về phân công, mức ưu tiên hay trạng thái đều được ghi nhận đồng thời vào bảng `ticket_history` để "
        "đảm bảo tính minh bạch và khả năng truy vết kiểm toán."
    )
    add_figure(
        doc,
        fig_dir / "fig_3_4_sequence.png",
        "Hình 3.4. Biểu đồ tuần tự quy trình tiếp nhận, phân công và xử lý yêu cầu",
        width_cm=15.4,
    )
    add_body(
        doc,
        "Vòng đời của mỗi yêu cầu hỗ trợ tuân theo mô hình chuyển trạng thái 4 bước như Hình 3.5: bắt đầu ở trạng thái "
        "Tiếp nhận (`new`), chuyển sang Đang xử lý (`in_progress`) khi kỹ thuật viên bắt đầu khắc phục, chuyển sang "
        "Hoàn thành (`resolved`) kèm ghi nhận thời điểm hoàn thành (`resolved_at`) và giải pháp (`resolution_note`), "
        "cuối cùng đóng phiếu (`closed`). Nếu sự cố tái diễn, kỹ thuật viên có thể mở lại phiếu về trạng thái Đang xử lý. "
        "Quy ước hạn cam kết SLA tương ứng theo từng mức độ ưu tiên được tổng hợp trong Bảng 3.3."
    )
    add_figure(
        doc,
        fig_dir / "fig_3_5_state_machine.png",
        "Hình 3.5. Sơ đồ chuyển trạng thái yêu cầu và chính sách cam kết SLA",
        width_cm=15.4,
    )
    add_styled_table(
        doc,
        caption="Bảng 3.3. Chính sách cam kết thời gian xử lý SLA theo mức độ ưu tiên",
        headers=["Mức ưu tiên", "Mã hệ thống", "Hạn SLA mục tiêu", "Phạm vi áp dụng tiêu biểu"],
        rows=[
            ["Khẩn cấp", "urgent", "2 giờ", "Sự cố ảnh hưởng diện rộng, phòng thi, máy chủ LMS, mất mạng toàn tòa nhà."],
            ["Cao", "high", "8 giờ", "Máy chiếu/máy in phòng học, lỗi phần mềm nghiệp vụ, khóa tài khoản giảng viên/SV."],
            ["Trung bình", "medium", "24 giờ", "Lỗi phần mềm văn phòng, Wi-Fi yếu cục bộ, sự cố thiết bị có máy thay thế tạm."],
            ["Thấp", "low", "72 giờ", "Cài đặt công cụ bổ sung, nâng cấp định kỳ, tư vấn kỹ thuật không khẩn cấp."],
        ],
        col_widths_cm=[2.6, 2.5, 3.0, 8.4],
        font_size=10.8,
    )

    add_h2(doc, "3.4. Thiết kế cơ sở dữ liệu quan hệ MySQL (Chuẩn 3NF)")
    add_body(
        doc,
        "Cơ sở dữ liệu `it_helpdesk_db` được thiết kế trên MySQL 8.0 sử dụng bộ máy InnoDB và bảng mã `utf8mb4_unicode_ci`, "
        "gồm 6 bảng quan hệ đạt chuẩn 3NF: `users`, `categories`, `tickets`, `ticket_comments`, `ticket_history` và "
        "`backup_logs`. Sơ đồ thực thể kết hợp (ERD) và mối quan hệ khóa ngoại được trình bày tại Hình 3.3; chi tiết "
        "từ điển dữ liệu các bảng được đặc tả trong các Bảng 3.4 đến Bảng 3.7."
    )
    add_figure(
        doc,
        fig_dir / "fig_3_3_erd.png",
        "Hình 3.3. Sơ đồ thực thể kết hợp (ERD) cơ sở dữ liệu MySQL 6 bảng chuẩn 3NF",
        width_cm=15.6,
    )

    add_styled_table(
        doc,
        caption="Bảng 3.4. Cấu trúc bảng users (Người dùng hệ thống)",
        headers=["Tên cột", "Kiểu dữ liệu", "Ràng buộc", "Mô tả ý nghĩa"],
        rows=[
            ["id", "INT", "PK, AUTO_INCREMENT", "Mã định danh duy nhất của người dùng"],
            ["full_name", "VARCHAR(120)", "NOT NULL", "Họ và tên đầy đủ"],
            ["email", "VARCHAR(150)", "NOT NULL, UNIQUE", "Địa chỉ email đăng nhập"],
            ["password_hash", "VARCHAR(255)", "NOT NULL", "Chuỗi băm mật khẩu scrypt kèm salt"],
            ["role", "ENUM", "NOT NULL, DEFAULT 'user'", "Vai trò: user, technician, admin"],
            ["department", "VARCHAR(120)", "NOT NULL", "Đơn vị / Khoa / Phòng ban công tác"],
            ["phone", "VARCHAR(25)", "NULL", "Số điện thoại liên hệ hỗ trợ"],
            ["is_active", "TINYINT(1)", "NOT NULL, DEFAULT 1", "Trạng thái hoạt động (1: mở, 0: khóa)"],
            ["created_at", "DATETIME", "DEFAULT CURRENT_TIMESTAMP", "Thời điểm tạo tài khoản"],
        ],
        col_widths_cm=[3.0, 3.2, 4.3, 6.0],
        font_size=10.5,
    )

    add_styled_table(
        doc,
        caption="Bảng 3.5. Cấu trúc bảng categories (Danh mục phân loại sự cố)",
        headers=["Tên cột", "Kiểu dữ liệu", "Ràng buộc", "Mô tả ý nghĩa"],
        rows=[
            ["id", "INT", "PK, AUTO_INCREMENT", "Mã định danh danh mục"],
            ["code", "VARCHAR(32)", "NOT NULL, UNIQUE", "Mã chuẩn: software, hardware, network, account"],
            ["name", "VARCHAR(100)", "NOT NULL", "Tên hiển thị: Phần mềm, Phần cứng, Mạng, Tài khoản"],
            ["description", "VARCHAR(255)", "NULL", "Mô tả phạm vi sự cố thuộc danh mục"],
            ["default_sla_hours", "INT", "NOT NULL, DEFAULT 24", "Thời gian SLA tham chiếu mặc định (giờ)"],
        ],
        col_widths_cm=[3.2, 3.0, 4.3, 6.0],
        font_size=10.5,
    )

    add_styled_table(
        doc,
        caption="Bảng 3.6. Cấu trúc bảng tickets (Yêu cầu hỗ trợ kỹ thuật)",
        headers=["Tên cột", "Kiểu dữ liệu", "Ràng buộc", "Mô tả ý nghĩa"],
        rows=[
            ["id", "INT", "PK, AUTO_INCREMENT", "Mã định danh nội bộ của phiếu"],
            ["ticket_code", "VARCHAR(24)", "NOT NULL, UNIQUE", "Mã phiếu nghiệp vụ dạng HT-YYYYMM-XXXX"],
            ["title", "VARCHAR(200)", "NOT NULL", "Tiêu đề tóm tắt sự cố"],
            ["description", "TEXT", "NOT NULL", "Mô tả chi tiết hiện tượng lỗi"],
            ["category_id", "INT", "FK → categories(id)", "Khóa ngoại liên kết phân loại sự cố"],
            ["priority", "ENUM", "low, medium, high, urgent", "Mức độ ưu tiên của yêu cầu"],
            ["status", "ENUM", "new, in_progress, resolved, closed", "Trạng thái xử lý hiện tại"],
            ["location", "VARCHAR(150)", "NULL", "Phòng học, phòng máy hoặc đơn vị phát sinh"],
            ["attachment_path", "VARCHAR(255)", "NULL", "Đường dẫn tệp ảnh chụp lỗi đính kèm"],
            ["requester_id", "INT", "FK → users(id)", "Người gửi yêu cầu hỗ trợ"],
            ["assignee_id", "INT", "FK → users(id), NULL", "Kỹ thuật viên được phân công phụ trách"],
            ["sla_due_at", "DATETIME", "NULL", "Thời hạn cam kết hoàn thành theo SLA"],
            ["resolved_at", "DATETIME", "NULL", "Thời điểm kỹ thuật viên xử lý hoàn thành"],
            ["resolution_note", "TEXT", "NULL", "Ghi chú nguyên nhân và biện pháp khắc phục"],
            ["created_at / updated_at", "DATETIME", "NOT NULL", "Thời điểm khởi tạo và cập nhật gần nhất"],
        ],
        col_widths_cm=[3.2, 3.0, 4.5, 5.8],
        font_size=10.3,
    )

    add_styled_table(
        doc,
        caption="Bảng 3.7. Cấu trúc các bảng ticket_comments, ticket_history và backup_logs",
        headers=["Tên bảng", "Các cột chính", "Quan hệ khóa ngoại & Vai trò nghiệp vụ"],
        rows=[
            ["ticket_comments", "id, ticket_id, user_id, content, is_internal, created_at", "FK tới tickets (ON DELETE CASCADE) và users. Lưu trao đổi giữa người gửi và KTV; cờ is_internal tách riêng ghi chú nội bộ."],
            ["ticket_history", "id, ticket_id, actor_id, action_type, old_value, new_value, note, created_at", "FK tới tickets và users. Ghi vết tự động mọi thao tác tạo phiếu, phân công, đổi mức ưu tiên và chuyển trạng thái."],
            ["backup_logs", "id, file_name, backup_type, format, size_bytes, created_by, status, note, created_at", "FK tới users (SET NULL). Quản lý lịch sử các bản sao lưu CSDL/Website và nhật ký các lần phục hồi dữ liệu."],
        ],
        col_widths_cm=[3.2, 5.8, 7.5],
        font_size=10.5,
    )

    add_h2(doc, "3.5. Thiết kế hệ thống RESTful API và hiện thực hóa mã nguồn")
    add_body(
        doc,
        "Tầng Backend Express.js cung cấp 20 điểm cuối (Endpoints) RESTful API được phân nhóm khoa học theo từng tài "
        "nguyên nghiệp vụ như đặc tả tại Bảng 3.8. Tất cả điểm cuối (ngoại trừ đăng nhập, đăng ký và healthcheck) đều "
        "bắt buộc đính kèm JWT hợp lệ và kiểm tra vai trò bằng middleware."
    )
    add_styled_table(
        doc,
        caption="Bảng 3.8. Đặc tả hệ thống RESTful API của Backend Express.js",
        headers=["Phương thức & Đường dẫn", "Quyền truy cập", "Chức năng nghiệp vụ"],
        rows=[
            ["POST /api/auth/login, /register", "Công khai", "Đăng nhập cấp JWT, đăng ký tài khoản người dùng mới"],
            ["GET /api/auth/me", "Đã đăng nhập", "Lấy thông tin hồ sơ người dùng hiện tại"],
            ["GET /api/tickets/categories", "Đã đăng nhập", "Trả về 4 danh mục sự cố chuẩn kèm SLA mặc định"],
            ["GET /api/tickets", "Đã đăng nhập", "Tìm kiếm, lọc đa tiêu chí (loại, trạng thái, ưu tiên, KTV, ngày)"],
            ["GET /api/tickets/export/csv", "Đã đăng nhập", "Xuất danh sách yêu cầu đang lọc ra tệp CSV chuẩn UTF-8 BOM"],
            ["POST /api/tickets", "Đã đăng nhập", "Gửi yêu cầu mới (hỗ trợ multipart/form-data đính kèm ảnh)"],
            ["GET /api/tickets/:id", "Chủ phiếu / Staff", "Xem chi tiết phiếu, danh sách bình luận và nhật ký lịch sử"],
            ["PATCH /api/tickets/:id/assign", "Admin / Tech", "Phân công hoặc thay đổi kỹ thuật viên phụ trách"],
            ["PATCH /api/tickets/:id/status", "Admin / Tech", "Cập nhật trạng thái Tiếp nhận → Đang xử lý → Hoàn thành"],
            ["PATCH /api/tickets/:id/priority", "Admin / Tech", "Điều chỉnh mức độ ưu tiên và tự động tính lại hạn SLA"],
            ["POST /api/tickets/:id/comments", "Chủ phiếu / Staff", "Gửi bình luận trao đổi hoặc ghi chú nội bộ KTV"],
            ["DELETE /api/tickets/:id", "Admin", "Xóa yêu cầu hỗ trợ (dọn dữ liệu rác hoặc kiểm thử phục hồi)"],
            ["GET /api/users/technicians", "Đã đăng nhập", "Danh sách KTV kèm số lượng phiếu đang phụ trách"],
            ["GET/POST/PATCH /api/users", "Admin", "Quản lý danh sách, tạo mới, phân quyền và khóa/mở tài khoản"],
            ["GET /api/stats/overview", "Đã đăng nhập", "Thống kê KPI, theo danh mục, trạng thái, ưu tiên, tháng, KTV"],
            ["GET /api/backups", "Admin", "Xem trạng thái CSDL hiện hành và lịch sử sao lưu"],
            ["POST /api/backups/create", "Admin", "Tạo bản sao lưu CSDL hoặc Website + CSDL (.sql & .json)"],
            ["GET /api/backups/download/:file", "Admin", "Tải tệp sao lưu về máy quản trị viên"],
            ["POST /api/backups/restore", "Admin", "Phục hồi toàn vẹn CSDL từ bản sao lưu đã chọn hoặc tải lên"],
        ],
        col_widths_cm=[5.6, 3.1, 7.8],
        font_size=10.2,
    )

    add_h3(doc, "3.5.1. Hiện thực tầng Backend (Node.js, Express.js và MySQL Adapter)")
    add_body(
        doc,
        "Mã nguồn Backend đặt trong thư mục `scr/backend/src/`, chia rõ thành các mô-đun: `config/db.js` (kết nối "
        "MySQL bằng `mysql2/promise` connection pool và tự động khởi tạo lược đồ khi chạy lần đầu, đồng thời hỗ trợ "
        "chế độ SQLite dự phòng cho kiểm thử tức thì), `middleware/auth.js` (xác thực JWT và RBAC), `utils/` (`password.js`, "
        "`jwt.js`, `sla.js`, `backupService.js`) và `routes/` (5 tệp định tuyến nghiệp vụ). Đoạn mã dưới đây minh họa "
        "xử lý cập nhật trạng thái phiếu kèm tự động gán thời điểm hoàn thành và lưu nhật ký kiểm toán:"
    )
    add_code_block(
        doc,
        """// scr/backend/src/routes/ticketRoutes.js — Cập nhật trạng thái yêu cầu
router.patch('/:id/status', requireAuth, requireRole('admin', 'technician'), async (req, res, next) => {
  const { status, resolution_note, note } = req.body || {};
  const ticket = await db.queryOne('SELECT * FROM tickets WHERE id = ?', [Number(req.params.id)]);
  const now = formatSqlDate(new Date());
  const nextResolvedAt = (status === 'resolved' || status === 'closed')
    ? (ticket.resolved_at || now) : null;
  const nextAssigneeId = (!ticket.assignee_id && status === 'in_progress')
    ? req.user.id : ticket.assignee_id;

  await db.execute(
    'UPDATE tickets SET status=?, assignee_id=?, resolved_at=?, resolution_note=?, updated_at=? WHERE id=?',
    [status, nextAssigneeId, nextResolvedAt, resolution_note ?? ticket.resolution_note, now, ticket.id]
  );
  await db.execute(
    'INSERT INTO ticket_history (ticket_id, actor_id, action_type, old_value, new_value, note, created_at) VALUES (?,?,?,?,?,?,?)',
    [ticket.id, req.user.id, 'status_changed', ticket.status, status, note || resolution_note, now]
  );
});""",
        title="Đoạn mã 3.1. Xử lý cập nhật trạng thái yêu cầu và ghi nhận lịch sử trong Express.js",
    )

    add_h3(doc, "3.5.2. Hiện thực tầng Frontend (Angular 19 Standalone & Signals)")
    add_body(
        doc,
        "Mã nguồn Frontend đặt tại `scr/frontend/src/app/`, tổ chức theo kiến trúc Angular 19 Standalone Components "
        "gồm 7 trang chức năng: `LoginComponent`, `DashboardComponent`, `TicketListComponent`, `TicketCreateComponent`, "
        "`TicketDetailComponent`, `UserManagementComponent` và `BackupRestoreComponent`. Bảng màu giao diện được "
        "thiết kế hài hòa theo nhận diện Trường Đại học Trà Vinh với xanh lam đậm (`#0B3D91`), xanh ngọc (`#0F766E`) "
        "trên nền sáng tinh gọn (`#F4F7FB`), giúp người dùng phân biệt nhanh trạng thái và mức độ ưu tiên chỉ qua ánh nhìn."
    )
    add_code_block(
        doc,
        """// scr/frontend/src/app/services/auth.interceptor.ts — Tự động đính kèm JWT Token
export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const auth = inject(AuthService);
  const token = auth.getToken();
  const authReq = token ? req.clone({ setHeaders: { Authorization: `Bearer ${token}` } }) : req;
  return next(authReq).pipe(
    catchError((err) => {
      if (err.status === 401 && !req.url.includes('/api/auth/login')) auth.logout();
      return throwError(() => err);
    })
  );
};""",
        title="Đoạn mã 3.2. HTTP Interceptor tự động gắn mã xác thực JWT trong Angular 19",
    )

    add_h3(doc, "3.5.3. Hiện thực giải pháp Sao lưu & Phục hồi Website, Cơ sở dữ liệu")
    add_body(
        doc,
        "Để đáp ứng trọn vẹn yêu cầu sao lưu và phục hồi cả Website lẫn Cơ sở dữ liệu của đề tài, hệ thống triển khai "
        "cơ chế bảo vệ 2 lớp: (1) Dịch vụ `backupService.js` tích hợp trong giao diện Quản trị cho phép xuất đồng thời "
        "tệp `.sql` (chuẩn MySQL) và `.json` (phục hồi 1-click toàn bộ 5 bảng nghiệp vụ kèm kiểm tra cấu trúc và tạm "
        "ngắt/bật lại ràng buộc khóa ngoại an toàn); và (2) Hai kịch bản PowerShell `setup/backup_system.ps1` và "
        "`setup/restore_system.ps1` tự động chạy `mysqldump`, nén toàn bộ mã nguồn Website + thư mục `uploads/` thành "
        "tệp `.zip` và xuất biên bản `manifest.json` chứa mã băm SHA-256 để xác minh toàn vẹn trước khi khôi phục."
    )

    # =========================================================================
    # CHƯƠNG 4. KẾT QUẢ NGHIÊN CỨU
    # =========================================================================
    add_chapter_heading(doc, "CHƯƠNG 4. KẾT QUẢ NGHIÊN CỨU", page_break_before=True)

    add_h2(doc, "4.1. Môi trường cài đặt và tập dữ liệu thử nghiệm")
    add_body(
        doc,
        "Hệ thống đã được cài đặt, biên dịch gói sản phẩm Angular production (`ng build --configuration production`) và "
        "kiểm chứng vận hành trên môi trường phát triển cục bộ cũng như đóng gói sẵn sàng cho triển khai container "
        "Docker Compose. Thông số môi trường thực nghiệm được tổng hợp tại Bảng 4.1."
    )
    add_styled_table(
        doc,
        caption="Bảng 4.1. Cấu hình môi trường cài đặt và chạy thử nghiệm hệ thống",
        headers=["Thành phần", "Công nghệ / Phiên bản", "Vai trò trong hệ thống"],
        rows=[
            ["Hệ điều hành", "Windows 11 Pro (64-bit) / Docker Linux", "Môi trường phát triển và đóng gói container"],
            ["Runtime Backend", "Node.js v25.2.0 + npm 11.6.2", "Thực thi máy chủ Express.js và bộ kiểm thử tự động"],
            ["Framework Backend", "Express.js 4.21 + mysql2 3.12 + Multer", "Cung cấp 20 RESTful API, xác thực JWT, tải tệp, sao lưu"],
            ["Framework Frontend", "Angular 19.2 + TypeScript 5.7 + RxJS 7.8", "Giao diện SPA đáp ứng (kích thước tải nén: 100,19 kB)"],
            ["Hệ quản trị CSDL", "MySQL 8.0 (InnoDB, UTF8mb4) / SQLite Demo", "Lưu trữ 6 bảng chuẩn hóa 3NF và dữ liệu thử nghiệm"],
            ["Triển khai & Sao lưu", "Docker Compose + Nginx + PowerShell", "Đóng gói 3 container và tự động sao lưu kiểm chứng SHA-256"],
        ],
        col_widths_cm=[3.5, 5.8, 7.2],
        font_size=10.5,
    )
    add_body(
        doc,
        "Tập dữ liệu thử nghiệm (`scr/database/seed.sql` và `setup/schema_and_seed.sql`) được xây dựng sát thực tế "
        "nghiệp vụ hỗ trợ kỹ thuật đại học, gồm 8 tài khoản (1 Quản trị viên, 3 Kỹ thuật viên chuyên trách Mạng, Phần mềm/"
        "Tài khoản, Phần cứng và 4 Người dùng gồm sinh viên, giảng viên, cán bộ), 4 danh mục sự cố chuẩn và 36 phiếu yêu "
        "cầu phát sinh trong 6 tháng (từ tháng 07/2026 đến tháng 12/2026) cùng bình luận và nhật ký lịch sử."
    )

    add_h2(doc, "4.2. Kết quả xây dựng giao diện chức năng ứng dụng")
    add_body(
        doc,
        "Các màn hình chức năng thực tế của ứng dụng Angular 19 sau khi biên dịch và chạy tích hợp cùng máy chủ "
        "Express.js được minh họa từ Hình 4.1 đến Hình 4.5. Giao diện tuân thủ bố cục nhất quán gồm thanh điều hướng "
        "bên trái theo phân quyền vai trò, thanh tiêu đề trên cùng và vùng nội dung thẻ (Card Layout) sắc nét."
    )
    add_figure(
        doc,
        fig_dir / "ui_01_login.png",
        "Hình 4.1. Giao diện đăng nhập hệ thống và chọn nhanh tài khoản thử nghiệm theo 3 vai trò",
        width_cm=15.0,
    )
    add_figure(
        doc,
        fig_dir / "ui_02_dashboard.png",
        "Hình 4.2. Giao diện Dashboard thống kê tổng quan theo phân loại, trạng thái, mức ưu tiên và thời gian",
        width_cm=15.0,
    )
    add_figure(
        doc,
        fig_dir / "ui_03_tickets.png",
        "Hình 4.3. Giao diện danh sách yêu cầu hỗ trợ kèm thanh tìm kiếm, bộ lọc đa tiêu chí và xuất báo cáo CSV",
        width_cm=15.0,
    )
    add_figure(
        doc,
        fig_dir / "ui_04_ticket_detail.png",
        "Hình 4.4. Giao diện chi tiết phiếu yêu cầu, điều phối phân công kỹ thuật viên, cập nhật trạng thái và nhật ký lịch sử",
        width_cm=15.0,
    )
    add_figure(
        doc,
        fig_dir / "ui_05_backup.png",
        "Hình 4.5. Giao diện quản trị Sao lưu và Phục hồi Website, Cơ sở dữ liệu (Admin)",
        width_cm=15.0,
    )

    add_h2(doc, "4.3. Kết quả thống kê và phân tích dữ liệu thử nghiệm")
    add_body(
        doc,
        "Trên tập dữ liệu thử nghiệm 36 yêu cầu hỗ trợ kỹ thuật, mô-đun thống kê (`/api/stats/overview`) tổng hợp chính "
        "xác các chỉ số vận hành theo thời gian thực như Bảng 4.2 và các biểu đồ trực quan từ Hình 4.6 đến Hình 4.8."
    )
    add_styled_table(
        doc,
        caption="Bảng 4.2. Tổng hợp số liệu thống kê thực nghiệm trên tập dữ liệu chuẩn (N = 36 phiếu)",
        headers=["Nhóm tiêu chí thống kê", "Phân mục chi tiết", "Số lượng", "Tỷ lệ (%)"],
        rows=[
            ["Theo phân loại sự cố", "Phần mềm / Phần cứng / Mạng / Tài khoản", "10 / 10 / 9 / 7", "27,8 / 27,8 / 25,0 / 19,4"],
            ["Theo trạng thái xử lý", "Tiếp nhận / Đang xử lý / Hoàn thành / Đã đóng", "4 / 4 / 17 / 11", "11,1 / 11,1 / 47,2 / 30,6"],
            ["Theo mức độ ưu tiên", "Khẩn cấp / Cao / Trung bình / Thấp", "6 / 13 / 11 / 6", "16,7 / 36,1 / 30,6 / 16,7"],
            ["Tỷ lệ hoàn thành chung", "Đã hoàn thành + Đã đóng (28 / 36 phiếu)", "28 phiếu", "77,8%"],
            ["Hiệu suất cam kết SLA", "Đúng hạn SLA trên các phiếu đã hoàn thành", "28 / 28 phiếu", "100,0%"],
            ["Thời gian xử lý trung bình", "Tính từ thời điểm tạo đến khi hoàn thành", "9,49 giờ", "Đạt chuẩn SLA"],
        ],
        col_widths_cm=[4.2, 6.3, 2.8, 3.2],
        font_size=10.5,
    )
    add_figure(
        doc,
        fig_dir / "fig_4_1_category_status.png",
        "Hình 4.6. Biểu đồ phân bố yêu cầu theo 4 danh mục chuẩn và tỷ lệ theo trạng thái xử lý",
        width_cm=15.2,
    )
    add_figure(
        doc,
        fig_dir / "fig_4_2_monthly_trend.png",
        "Hình 4.7. Biểu đồ xu hướng số lượng yêu cầu hỗ trợ kỹ thuật theo 6 tháng (07/2026 – 12/2026)",
        width_cm=15.0,
    )
    add_figure(
        doc,
        fig_dir / "fig_4_3_priority_sla_tech.png",
        "Hình 4.8. Biểu đồ phân bố mức độ ưu tiên và khối lượng xử lý theo từng kỹ thuật viên",
        width_cm=15.2,
    )

    add_h2(doc, "4.4. Kết quả kiểm thử chức năng và sao lưu – phục hồi hệ thống")
    add_body(
        doc,
        "Để đảm bảo tính đúng đắn khách quan trước khi bàn giao, đề tài xây dựng bộ kiểm thử tích hợp tự động tại "
        "`scr/backend/src/tests/api.test.js` gồm 10 kịch bản bao phủ toàn bộ luồng nghiệp vụ từ xác thực, phân quyền, "
        "tạo phiếu, phân công, cập nhật trạng thái, tìm kiếm xuất CSV, thống kê cho đến kịch bản sao lưu – xóa giả lập "
        "sự cố – phục hồi dữ liệu. Toàn bộ 10/10 ca kiểm thử đều vượt qua thành công (Bảng 4.3)."
    )
    add_styled_table(
        doc,
        caption="Bảng 4.3. Kết quả thực thi bộ kiểm thử tích hợp tự động (api.test.js)",
        headers=["Mã ca", "Nội dung kịch bản kiểm thử", "Thời gian", "Kết quả"],
        rows=[
            ["TC-01", "Kiểm tra Healthcheck API & tự động khởi tạo dữ liệu mẫu", "23 ms", "ĐẠT"],
            ["TC-02", "Đăng nhập đúng/sai mật khẩu và cấp phát JWT cho cả 3 vai trò", "304 ms", "ĐẠT"],
            ["TC-03", "Truy vấn 4 danh mục chuẩn (Phần mềm, Phần cứng, Mạng, Tài khoản)", "8 ms", "ĐẠT"],
            ["TC-04", "Người dùng gửi yêu cầu mới, sinh mã phiếu HT-YYYYMM-XXXX và hạn SLA", "24 ms", "ĐẠT"],
            ["TC-05", "Kiểm tra RBAC: Người dùng thường bị trả về HTTP 403 khi phân công/sao lưu", "10 ms", "ĐẠT"],
            ["TC-06", "Admin phân công kỹ thuật viên và điều chỉnh mức ưu tiên lên Khẩn cấp", "46 ms", "ĐẠT"],
            ["TC-07", "KTV chuyển trạng thái Tiếp nhận → Đang xử lý → Hoàn thành & bình luận", "69 ms", "ĐẠT"],
            ["TC-08", "Tìm kiếm lọc theo loại, trạng thái, khoảng thời gian và xuất tệp CSV", "16 ms", "ĐẠT"],
            ["TC-09", "Kiểm tra số liệu API thống kê tổng hợp đa chiều (/api/stats/overview)", "36 ms", "ĐẠT"],
            ["TC-10", "Tạo bản sao lưu → Xóa phiếu mô phỏng sự cố → Phục hồi nguyên vẹn 100%", "747 ms", "ĐẠT"],
        ],
        col_widths_cm=[1.8, 10.6, 2.2, 1.9],
        font_size=10.3,
    )

    add_body(
        doc,
        "Song song với kiểm thử API, kịch bản sao lưu và phục hồi hệ thống 2 lớp (Hình 4.9) cũng được thực thi kiểm "
        "chứng thực tế trên Windows PowerShell (`setup/backup_system.ps1` và `setup/restore_system.ps1`), ghi nhận "
        "kết quả chi tiết trong Bảng 4.4."
    )
    add_figure(
        doc,
        fig_dir / "fig_4_4_backup_restore_flow.png",
        "Hình 4.9. Sơ đồ quy trình Sao lưu & Phục hồi Website và CSDL 2 lớp bảo vệ",
        width_cm=15.4,
    )
    add_styled_table(
        doc,
        caption="Bảng 4.4. Kết quả thực nghiệm kịch bản Sao lưu – Mô phỏng sự cố – Phục hồi",
        headers=["Kịch bản thực nghiệm", "Đầu ra tạo thành", "Kiểm chứng toàn vẹn", "Kết quả"],
        rows=[
            ["Lớp 1: Sao lưu qua Web Admin UI", "Tệp .sql (31,9 KB) + .json + ghi backup_logs", "Khôi phục lại đủ 37/37 phiếu sau khi xóa thử 1 phiếu", "ĐẠT 100%"],
            ["Lớp 2: Script backup_system.ps1", "it_helpdesk_db.sql (38,2 KB) + website_source.zip (79,5 KB) + manifest.json", "Sinh mã băm SHA-256 cho toàn bộ tệp sao lưu", "ĐẠT 100%"],
            ["Lớp 2: Script restore_system.ps1", "Xác minh SHA-256 → Giải nén uploads & nạp lại CSDL", "Khớp 100% chữ ký SHA-256, phục hồi không lỗi", "ĐẠT 100%"],
        ],
        col_widths_cm=[4.2, 5.2, 4.9, 2.2],
        font_size=10.3,
    )

    add_body(
        doc,
        "Về trải nghiệm vận hành thực tế trên Docker Compose (`name: tvu-it-helpdesk`), cả 3 container gồm "
        "`tvu_helpdesk_mysql` (MySQL 8.0 chạy chuẩn `--character-set-server=utf8mb4 --collation-server=utf8mb4_unicode_ci`, "
        "healthcheck TCP cổng 3306, ánh xạ cổng host `3307`), `tvu_helpdesk_backend` (Node.js/Express.js cổng `3001`, "
        "tự động chờ MySQL sẵn sàng và kết nối trực tiếp ở chế độ `db_client: mysql`) và `tvu_helpdesk_frontend` "
        "(Nginx 1.27 phục vụ gói Angular 19 production 100,15 kB và reverse proxy `/api/` tại cổng `4200`) đều khởi "
        "chạy ổn định, hiển thị tiếng Việt có dấu chính xác trên toàn bộ dữ liệu mẫu và tương tác người dùng."
    )
    add_body(
        doc,
        "Ngoài kiểm thử tự động API và kịch bản Docker, một video trình diễn toàn trình từ màn hình đăng nhập đi qua "
        "đầy đủ 10 ca sử dụng (tạo phiếu sự cố mạng phòng PM-04, lọc đa tiêu chí, phân công KTV Trần Hoàng Minh, chuyển "
        "trạng thái Đang xử lý → Hoàn thành kèm bình luận và sao lưu MySQL trực tiếp) đã được ghi nhận và lưu trữ trong "
        "thư mục `thesis/abs/Demo_Website_Quan_ly_yeu_cau_ho_tro_ky_thuat.mp4` phục vụ trình chiếu trước Hội đồng."
    )

    add_h2(doc, "4.5. Đánh giá ưu điểm và hạn chế của hệ thống")
    add_styled_table(
        doc,
        caption="Bảng 4.5. Đối chiếu mức độ hoàn thành yêu cầu của Đề tài 1",
        headers=["Yêu cầu của Đề tài 1", "Trạng thái hiện thực", "Minh chứng kiểm chứng"],
        rows=[
            ["Gửi yêu cầu hỗ trợ khi gặp sự cố", "Hoàn thành 100%", "Form tạo phiếu + đính kèm ảnh (TC-04, Hình 4.3)"],
            ["Phân loại Phần mềm, Phần cứng, Mạng, Tài khoản", "Hoàn thành 100%", "Bảng categories 4 loại chuẩn (TC-03, Hình 4.6)"],
            ["Quản lý mức độ ưu tiên từng yêu cầu", "Hoàn thành 100%", "4 mức ưu tiên gắn tự động tính SLA (TC-06, Hình 3.5)"],
            ["Phân công người phụ trách xử lý", "Hoàn thành 100%", "Phân công KTV kèm tải hiện tại + lịch sử (TC-06, Hình 4.4)"],
            ["Cập nhật trạng thái Tiếp nhận, Đang xử lý, Hoàn thành", "Hoàn thành 100%", "Stepper 3 bước + API cập nhật + Audit Trail (TC-07)"],
            ["Tìm kiếm & thống kê theo loại, trạng thái, thời gian", "Hoàn thành 100%", "Bộ lọc đa tiêu chí + CSV + Dashboard (TC-08, TC-09)"],
            ["Sao lưu và phục hồi Website, CSDL", "Hoàn thành 100%", "Web UI 1-click + PowerShell SHA-256 (TC-10, Bảng 4.4)"],
            ["Công nghệ Angular, Node.js, Express.js, MySQL", "Hoàn thành 100%", "Build Angular 19 thành công + Express + MySQL/Docker"],
        ],
        col_widths_cm=[5.8, 3.5, 7.2],
        font_size=10.4,
    )
    add_h3(doc, "4.5.1. Ưu điểm đạt được")
    add_bullet(doc, "Kiến trúc hiện đại, dễ mở rộng: ", "Tách biệt hoàn toàn Frontend Angular 19 và Backend Express.js/MySQL qua chuẩn RESTful API, đóng gói sẵn sàng trên Docker Compose.")
    add_bullet(doc, "Giao diện hài hòa, trực quan: ", "Thiết kế sạch sẽ theo tông xanh TVU, biểu thị trạng thái và mức ưu tiên bằng hệ thống thẻ màu rõ ràng, hỗ trợ màn hình di động.")
    add_bullet(doc, "Minh bạch và an toàn dữ liệu cao: ", "Ghi vết đầy đủ lịch sử thay đổi, phân quyền chặt chẽ RBAC và sở hữu giải pháp sao lưu – phục hồi 2 lớp có kiểm chứng SHA-256.")

    add_h3(doc, "4.5.2. Hạn chế còn tồn tại")
    add_bullet(doc, "Chưa tích hợp thông báo đẩy thời gian thực (WebSocket/Email SMTP): ", "Người dùng hiện cần tải lại trang hoặc vào chi tiết phiếu để xem phản hồi mới từ kỹ thuật viên.")
    add_bullet(doc, "Chưa có mô-đun Cơ sở tri thức tự phục vụ (Knowledge Base): ", "Các lỗi phổ biến như quên mật khẩu hay lỗi Wi-Fi chưa có kho bài hướng dẫn tự khắc phục gắn kèm trước khi gửi phiếu.")
    add_bullet(doc, "Chưa tích hợp đăng nhập một lần (SSO/LDAP): ", "Tài khoản hiện quản lý độc lập trong CSDL ứng dụng thay vì đồng bộ trực tiếp với hệ thống xác thực tập trung của nhà trường.")

    # =========================================================================
    # CHƯƠNG 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
    # =========================================================================
    add_chapter_heading(doc, "CHƯƠNG 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", page_break_before=True)

    add_h2(doc, "5.1. Kết luận")
    add_body(
        doc,
        "Qua thời gian nghiên cứu và thực hiện Thực tập Đồ án Cơ sở ngành, đề tài “Thiết kế Website quản lý yêu cầu "
        "hỗ trợ kỹ thuật” đã hoàn thành toàn bộ các mục tiêu đề ra:"
    )
    add_bullet(doc, "Về mặt lý thuyết: ", "Hệ thống hóa cơ sở nghiệp vụ IT Helpdesk theo chuẩn ITSM/ITIL, kiến trúc ứng dụng SPA – RESTful API, công nghệ Angular 19, Node.js, Express.js, MySQL chuẩn 3NF, bảo mật JWT/RBAC và kỹ thuật sao lưu – phục hồi dữ liệu.")
    add_bullet(doc, "Về mặt sản phẩm phần mềm: ", "Xây dựng hoàn chỉnh Website quản lý yêu cầu hỗ trợ kỹ thuật đáp ứng đầy đủ các chức năng gửi yêu cầu, phân loại 4 nhóm sự cố, quản lý mức ưu tiên gắn SLA, phân công kỹ thuật viên, cập nhật vòng đời trạng thái, bình luận, lưu vết lịch sử, tìm kiếm lọc đa tiêu chí, xuất báo cáo CSV, Dashboard thống kê trực quan và sao lưu – phục hồi 2 lớp.")
    add_bullet(doc, "Về mặt kiểm chứng thực nghiệm: ", "Ứng dụng Angular biên dịch production thành công không lỗi; vượt qua 10/10 ca kiểm thử tích hợp tự động (100%); kịch bản sao lưu và phục hồi Website cùng CSDL đảm bảo toàn vẹn 100% có xác minh SHA-256.")

    add_h2(doc, "5.2. Hướng phát triển")
    add_body(
        doc,
        "Để nâng cao giá trị triển khai thực tế ở quy mô toàn trường đại học hoặc doanh nghiệp lớn trong giai đoạn tiếp "
        "theo, hệ thống kiến nghị mở rộng theo các hướng nghiên cứu và phát triển sau:"
    )
    add_bullet(doc, "Tích hợp thông báo thời gian thực (Socket.IO, Email SMTP và Telegram/Zalo Bot): ", "Tự động cảnh báo kỹ thuật viên ngay khi có phiếu khẩn cấp hoặc sắp quá hạn SLA, đồng thời gửi email xác nhận cho người gửi khi sự cố hoàn thành.")
    add_bullet(doc, "Xây dựng Cơ sở tri thức (Knowledge Base) và Trợ lý AI phân loại tự động: ", "Ứng dụng mô hình xử lý ngôn ngữ tự nhiên tiếng Việt gợi ý bài hướng dẫn khắc phục nhanh và tự động phân loại danh mục, mức độ ưu tiên từ mô tả sự cố.")
    add_bullet(doc, "Tích hợp xác thực tập trung SSO (OAuth2 / Microsoft Entra ID / LDAP): ", "Cho phép sinh viên và giảng viên đăng nhập trực tiếp bằng tài khoản email chính thức của Trường Đại học Trà Vinh.")
    add_bullet(doc, "Bổ sung đánh giá mức độ hài lòng (CSAT) và ứng dụng di động cho KTV: ", "Thu thập phản hồi 1–5 sao sau khi đóng phiếu và hỗ trợ kỹ thuật viên quét mã QR thiết bị phòng học để lập biên bản bảo trì ngay tại hiện trường.")

    # =========================================================================
    # DANH MỤC TÀI LIỆU THAM KHẢO (CHUẨN IEEE, SẮP XẾP ĐÚNG THỨ TỰ TỪ ĐIỂN A-Z)
    # =========================================================================
    add_chapter_heading(doc, "DANH MỤC TÀI LIỆU THAM KHẢO", page_break_before=True)
    refs = [
        "[1] AXELOS, ITIL Foundation: ITIL 4 Edition, The Stationery Office (TSO), London, United Kingdom, 2019.",
        "[2] C. Banks and E. Porcello, Learning React and Modern Single-Page Web Architectures, 2nd ed., O'Reilly Media, Sebastopol, CA, 2020.",
        "[3] M. Casciaro and L. Mammino, Node.js Design Patterns: Design and implement production-grade Node.js applications, 3rd ed., Packt Publishing, Birmingham, 2020.",
        "[4] R. Elmasri and S. B. Navathe, Fundamentals of Database Systems, 7th ed., Pearson Education, Hoboken, NJ, 2016.",
        "[5] R. T. Fielding, Architectural Styles and the Design of Network-based Software Architectures, Ph.D. dissertation, University of California, Irvine, 2000.",
        "[6] Google Angular Team, Angular Official Documentation (v19): Standalone Components, Signals, Router and HttpClient, 2025. [Online]. Available: https://angular.dev",
        "[7] M. Jones, J. Bradley, and N. Sakimura, JSON Web Token (JWT), Internet Engineering Task Force (IETF), RFC 7519, May 2015.",
        "[8] OpenJS Foundation, Express.js Fast, unopinionated, minimalist web framework for Node.js, Official Guide & API Reference, 2025. [Online]. Available: https://expressjs.com",
        "[9] Oracle Corporation, MySQL 8.0 Reference Manual: InnoDB Storage Engine, Indexing and mysqldump Backup Utility, 2025. [Online]. Available: https://dev.mysql.com/doc/",
        "[10] OWASP Foundation, OWASP Password Storage Cheat Sheet & REST Security Cheat Sheet, 2025. [Online]. Available: https://cheatsheetseries.owasp.org",
        "[11] W. Curtis Preston, Modern Data Protection: Ensuring Recoverability of All Modern Workloads, O'Reilly Media, Sebastopol, CA, 2021.",
        "[12] R. S. Sandhu, E. J. Coyne, H. L. Feinstein, and C. E. Youman, Role-Based Access Control Models, IEEE Computer, vol. 29, no. 2, pp. 38–47, Feb. 1996.",
    ]
    for ref in refs:
        p = doc.add_paragraph(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12.5)

    # =========================================================================
    # PHỤ LỤC & LINK GITHUB REPOSITORY (TRANG CUỐI QUYỂN BÁO CÁO)
    # =========================================================================
    add_chapter_heading(doc, "PHỤ LỤC", page_break_before=True)

    add_h2(doc, "Phụ lục A. Danh sách tài khoản thử nghiệm hệ thống")
    add_styled_table(
        doc,
        caption="Bảng A.1. Tài khoản demo phục vụ kiểm thử và báo cáo Hội đồng",
        headers=["Vai trò", "Họ và tên", "Email đăng nhập", "Mật khẩu"],
        rows=[
            ["Quản trị viên (Admin)", "Nguyễn Văn Quản Trị", "admin@tvu.edu.vn", "Admin@123"],
            ["Kỹ thuật viên Mạng", "Trần Hoàng Minh", "ktv.minh@tvu.edu.vn", "Tech@123"],
            ["Kỹ thuật viên Phần mềm/TK", "Lê Thị Thu Hà", "ktv.ha@tvu.edu.vn", "Tech@123"],
            ["Kỹ thuật viên Phần cứng", "Phạm Quốc Bảo", "ktv.bao@tvu.edu.vn", "Tech@123"],
            ["Người dùng (Sinh viên)", "Nguyễn Minh An", "sv.an@st.tvu.edu.vn", "User@123"],
            ["Người dùng (Giảng viên)", "Võ Thị Ngọc Mai", "gv.mai@tvu.edu.vn", "User@123"],
        ],
        col_widths_cm=[4.2, 4.4, 4.9, 3.0],
        font_size=10.5,
    )

    add_h2(doc, "Phụ lục B. Hướng dẫn cài đặt, chạy ứng dụng và sao lưu – phục hồi")
    add_code_block(
        doc,
        """# Cách 1: Cài đặt & khởi chạy nhanh bằng PowerShell trên Windows
.\\setup\\install_and_run.ps1
# Truy cập ứng dụng tại: http://localhost:3000

# Cách 2: Triển khai đầy đủ 3 container (MySQL 8.0 + Express API + Angular Nginx)
cd docker
docker compose up --build -d
# Truy cập Website tại: http://localhost:4200  |  API: http://localhost:3000/api/health

# Chạy bộ kiểm thử tự động tích hợp (10 ca kiểm thử)
node scr/backend/src/tests/api.test.js

# Thực hiện sao lưu toàn bộ Website + CSDL kèm kiểm chứng SHA-256
.\\setup\\backup_system.ps1 -OutputRoot backups

# Thực hiện phục hồi từ thư mục sao lưu đã tạo
.\\setup\\restore_system.ps1 -BackupFolder .\\backups\\full_backup_<TIMESTAMP> -RestoreWebsiteFiles""",
        title="Phụ lục B.1. Các lệnh cài đặt, vận hành, kiểm thử và sao lưu – phục hồi",
    )

    add_h2(doc, "Phụ lục C. Thông tin kho mã nguồn GitHub Repository")
    add_body(
        doc,
        "Toàn bộ mã nguồn Backend (Node.js/Express.js), Frontend (Angular 19), lược đồ và dữ liệu mẫu MySQL, kịch bản "
        "Docker, kịch bản sao lưu – phục hồi PowerShell, báo cáo tiến độ hàng tuần, quyển báo cáo Word và slide thuyết "
        "trình được quản lý tập trung theo đúng quy định của Khoa Công nghệ thông tin – Trường Đại học Trà Vinh tại:"
    )
    p_git = doc.add_paragraph(style="Normal")
    p_git.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_git.paragraph_format.space_before = Pt(12)
    p_git.paragraph_format.space_after = Pt(12)
    r_git = p_git.add_run(f"GitHub Repository:\n{GITHUB_URL}")
    r_git.font.name = "Times New Roman"
    r_git.font.size = Pt(13)
    r_git.bold = True
