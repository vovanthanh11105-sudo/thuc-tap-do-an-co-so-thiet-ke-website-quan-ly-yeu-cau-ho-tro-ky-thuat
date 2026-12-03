"""
Nội dung phần đầu (Bìa chính, Bìa phụ, Lời cam đoan, Lời cảm ơn, Nhận xét,
Mục lục, Danh mục viết tắt/bảng/hình, Tóm tắt), phần MỞ ĐẦU, CHƯƠNG 1 và CHƯƠNG 2
cho Báo cáo Thực tập Đồ án Cơ sở ngành – Đề tài 1:
Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật.
"""

from pathlib import Path
from typing import Dict

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from thesis.docx_helpers import (
    add_body,
    add_bullet,
    add_chapter_heading,
    add_cover_page,
    add_h2,
    add_h3,
    add_page_number_footer,
    add_styled_table,
    add_toc_field,
    apply_cover_page_border,
    set_page_number_format,
    setup_section_margins,
)


def _add_comment_sheet(doc: Document, title: str, signer_title: str) -> None:
    add_chapter_heading(doc, title, page_break_before=True)
    for _ in range(18):
        p = doc.add_paragraph(style="Normal")
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run("." * 102)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12.5)

    p_date = doc.add_paragraph(style="Normal")
    p_date.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_date.paragraph_format.space_before = Pt(12)
    r_d = p_date.add_run("Vĩnh Long, ngày ..... tháng ..... năm 2026")
    r_d.font.name = "Times New Roman"
    r_d.font.size = Pt(13)
    r_d.italic = True

    p_sig = doc.add_paragraph(style="Normal")
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(4)
    r_s = p_sig.add_run(f"{signer_title}\n(Ký và ghi rõ họ tên)")
    r_s.font.name = "Times New Roman"
    r_s.font.size = Pt(13)
    r_s.bold = True


def build_front_matter(doc: Document, logo_path: Path, stats: Dict) -> None:
    # Section 1: Bìa chính (viền đôi xanh TVU, không đánh số trang)
    sec1 = doc.sections[0]
    setup_section_margins(sec1)
    apply_cover_page_border(sec1, double_border=True)
    add_cover_page(doc, logo_path=logo_path, is_main_cover=True)

    # Section 2: Bìa phụ (không viền, không đánh số trang)
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    setup_section_margins(sec2)
    sec2.footer.is_linked_to_previous = False
    add_cover_page(doc, logo_path=logo_path, is_main_cover=False)

    # Section 3: Phần đầu đánh số trang La Mã thường (i, ii, iii...)
    sec3 = doc.add_section(WD_SECTION.NEW_PAGE)
    setup_section_margins(sec3)
    set_page_number_format(sec3, num_fmt="lowerRoman", start=1)
    add_page_number_footer(sec3)

    # Lời cam đoan
    add_chapter_heading(doc, "LỜI CAM ĐOAN", page_break_before=False)
    add_body(
        doc,
        "Tôi xin cam đoan toàn bộ nội dung quyển Báo cáo Thực tập Đồ án Cơ sở ngành với đề tài "
        "“Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật” cùng phần mã nguồn chương trình, cơ sở dữ liệu, "
        "kịch bản sao lưu – phục hồi và các kết quả thử nghiệm kèm theo là sản phẩm nghiên cứu, thiết kế và "
        "xây dựng nghiêm túc của bản thân dưới sự hướng dẫn trực tiếp của ThS. Nguyễn Nhứt Lam."
    )
    add_body(
        doc,
        "Mọi tài liệu tham khảo, chuẩn kỹ thuật, khung phát triển phần mềm và mã nguồn mở được sử dụng trong "
        "đồ án đều được trích dẫn đầy đủ, trung thực và rõ ràng trong Danh mục tài liệu tham khảo theo định dạng IEEE. "
        "Tôi xin hoàn toàn chịu trách nhiệm trước Khoa Công nghệ thông tin, Trường Kỹ thuật và Công nghệ, "
        "Trường Đại học Trà Vinh về tính trung thực của đồ án này."
    )
    p_s = doc.add_paragraph(style="Normal")
    p_s.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_s.paragraph_format.space_before = Pt(18)
    r_s = p_s.add_run("Vĩnh Long, ngày ..... tháng ..... năm 2026\nSinh viên thực hiện\n\n\n[Họ và tên sinh viên]")
    r_s.font.name = "Times New Roman"
    r_s.font.size = Pt(13)
    r_s.italic = True

    # Lời cảm ơn
    add_chapter_heading(doc, "LỜI CẢM ƠN", page_break_before=True)
    add_body(
        doc,
        "Trong suốt thời gian học tập và rèn luyện tại Khoa Công nghệ thông tin, Trường Kỹ thuật và Công nghệ, "
        "Trường Đại học Trà Vinh, tôi đã nhận được rất nhiều sự quan tâm, giảng dạy tận tâm của quý Thầy, Cô. "
        "Học phần Thực tập Đồ án Cơ sở ngành là cơ hội quý báu giúp tôi vận dụng tổng hợp các kiến thức nền tảng "
        "về lập trình web, cơ sở dữ liệu quan hệ, phân tích thiết kế hệ thống và quy trình quản lý dự án phần mềm "
        "để xây dựng một sản phẩm hoàn chỉnh."
    )
    add_body(
        doc,
        "Tôi xin gửi lời cảm ơn chân thành và sâu sắc nhất tới ThS. Nguyễn Nhứt Lam — Giảng viên hướng dẫn — "
        "người đã định hướng đề tài, theo sát từng bước phân tích nghiệp vụ, góp ý kiến trúc hệ thống, chuẩn hóa "
        "quy trình sao lưu – phục hồi dữ liệu và tận tình chỉnh sửa quyển báo cáo trong suốt quá trình thực hiện."
    )
    add_body(
        doc,
        "Tôi cũng xin chân thành cảm ơn Ban Lãnh đạo Khoa Công nghệ thông tin, quý Thầy, Cô phản biện, cùng gia đình "
        "và bạn bè đã luôn động viên, hỗ trợ điều kiện học tập để tôi hoàn thành đúng tiến độ đề tài này. "
        "Mặc dù đã rất nỗ lực hoàn thiện sản phẩm, báo cáo chắc chắn vẫn còn những thiếu sót nhất định; tôi rất mong "
        "nhận được những ý kiến đóng góp quý báu từ quý Thầy, Cô để tiếp tục hoàn thiện hệ thống trong các học phần tiếp theo."
    )

    # Trang nhận xét GVHD và GV chấm
    _add_comment_sheet(doc, "NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN", "Giảng viên hướng dẫn")
    _add_comment_sheet(doc, "NHẬN XÉT CỦA GIẢNG VIÊN CHẤM ĐỒ ÁN", "Giảng viên chấm đồ án")

    # Mục lục tự động
    add_chapter_heading(doc, "MỤC LỤC", page_break_before=True)
    add_toc_field(doc)

    # Danh mục chữ viết tắt (xếp theo thứ tự bảng chữ cái A-Z)
    add_chapter_heading(doc, "DANH MỤC CHỮ VIẾT TẮT", page_break_before=True)
    add_styled_table(
        doc,
        caption="Bảng danh mục các chữ viết tắt sử dụng trong đồ án",
        headers=["Chữ viết tắt", "Thuật ngữ tiếng Anh", "Ý nghĩa tiếng Việt"],
        rows=[
            ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
            ["CORS", "Cross-Origin Resource Sharing", "Cơ chế chia sẻ tài nguyên khác nguồn"],
            ["CRUD", "Create, Read, Update, Delete", "Bốn thao tác cơ bản: Tạo, Đọc, Cập nhật, Xóa"],
            ["CSDL", "Database", "Cơ sở dữ liệu"],
            ["CSV", "Comma-Separated Values", "Định dạng tệp dữ liệu phân tách bằng dấu phẩy"],
            ["ERD", "Entity-Relationship Diagram", "Sơ đồ thực thể kết hợp"],
            ["HTTP", "Hypertext Transfer Protocol", "Giao thức truyền tải siêu văn bản"],
            ["ITIL", "Information Technology Infrastructure Library", "Bộ chuẩn quản lý dịch vụ công nghệ thông tin"],
            ["ITSM", "IT Service Management", "Quản lý dịch vụ công nghệ thông tin"],
            ["JSON", "JavaScript Object Notation", "Định dạng trao đổi dữ liệu gọn nhẹ dạng đối tượng"],
            ["JWT", "JSON Web Token", "Chuỗi mã thông báo xác thực không trạng thái chuẩn RFC 7519"],
            ["KTV", "IT Support Technician", "Kỹ thuật viên hỗ trợ kỹ thuật"],
            ["RBAC", "Role-Based Access Control", "Kiểm soát truy cập dựa trên vai trò"],
            ["REST", "Representational State Transfer", "Kiến trúc thiết kế dịch vụ web phi trạng thái"],
            ["SHA-256", "Secure Hash Algorithm 256-bit", "Thuật toán băm mật mã kiểm tra toàn vẹn tệp tin"],
            ["SLA", "Service Level Agreement", "Cam kết mức độ dịch vụ (thời hạn xử lý sự cố)"],
            ["SPA", "Single Page Application", "Ứng dụng web đơn trang"],
            ["SQL", "Structured Query Language", "Ngôn ngữ truy vấn có cấu trúc"],
            ["UML", "Unified Modeling Language", "Ngôn ngữ mô hình hóa thống nhất"],
        ],
        col_widths_cm=[2.8, 6.2, 7.5],
        font_size=11.0,
    )

    # Danh mục bảng biểu
    add_chapter_heading(doc, "DANH MỤC BẢNG BIỂU", page_break_before=True)
    add_styled_table(
        doc,
        caption="Danh mục các bảng biểu chính trong nội dung đồ án",
        headers=["Ký hiệu", "Tên bảng biểu", "Chương"],
        rows=[
            ["Bảng 1.1", "So sánh các hệ thống quản lý yêu cầu hỗ trợ kỹ thuật phổ biến", "Chương 1"],
            ["Bảng 2.1", "So sánh Angular với các khung phát triển giao diện Frontend phổ biến", "Chương 2"],
            ["Bảng 2.2", "So sánh các cơ chế xác thực Session Cookie và JWT", "Chương 2"],
            ["Bảng 3.1", "Danh mục yêu cầu chức năng của hệ thống TVU IT Helpdesk", "Chương 3"],
            ["Bảng 3.2", "Ma trận phân quyền truy cập theo vai trò (RBAC Matrix)", "Chương 3"],
            ["Bảng 3.3", "Chính sách cam kết thời gian xử lý SLA theo mức độ ưu tiên", "Chương 3"],
            ["Bảng 3.4", "Cấu trúc bảng users (Người dùng hệ thống)", "Chương 3"],
            ["Bảng 3.5", "Cấu trúc bảng categories (Danh mục phân loại sự cố)", "Chương 3"],
            ["Bảng 3.6", "Cấu trúc bảng tickets (Yêu cầu hỗ trợ kỹ thuật)", "Chương 3"],
            ["Bảng 3.7", "Cấu trúc bảng ticket_comments, ticket_history và backup_logs", "Chương 3"],
            ["Bảng 3.8", "Đặc tả hệ thống RESTful API của Backend Express.js", "Chương 3"],
            ["Bảng 4.1", "Cấu hình môi trường cài đặt và chạy thử nghiệm hệ thống", "Chương 4"],
            ["Bảng 4.2", "Tổng hợp số liệu thống kê tập dữ liệu thử nghiệm (N = 36 phiếu)", "Chương 4"],
            ["Bảng 4.3", "Kết quả thực thi bộ kiểm thử tích hợp tự động (10/10 ca kiểm thử)", "Chương 4"],
            ["Bảng 4.4", "Kết quả thực nghiệm kịch bản Sao lưu – Mô phỏng sự cố – Phục hồi", "Chương 4"],
            ["Bảng 4.5", "Đánh giá mức độ đáp ứng yêu cầu Đề tài 1", "Chương 4"],
        ],
        col_widths_cm=[2.4, 11.4, 2.7],
        font_size=11.0,
    )

    # Danh mục hình ảnh, sơ đồ
    add_chapter_heading(doc, "DANH MỤC HÌNH ẢNH, SƠ ĐỒ", page_break_before=True)
    add_styled_table(
        doc,
        caption="Danh mục các hình ảnh, sơ đồ và biểu đồ minh họa trong đồ án",
        headers=["Ký hiệu", "Tên hình ảnh / sơ đồ", "Chương"],
        rows=[
            ["Hình 3.1", "Sơ đồ Use Case tổng thể hệ thống quản lý yêu cầu hỗ trợ kỹ thuật", "Chương 3"],
            ["Hình 3.2", "Sơ đồ kiến trúc 3 tầng (Angular 19 – Express.js – MySQL 8.0)", "Chương 3"],
            ["Hình 3.3", "Sơ đồ thực thể kết hợp (ERD) cơ sở dữ liệu MySQL 6 bảng chuẩn 3NF", "Chương 3"],
            ["Hình 3.4", "Biểu đồ tuần tự quy trình tiếp nhận, phân công và xử lý yêu cầu", "Chương 3"],
            ["Hình 3.5", "Sơ đồ chuyển trạng thái yêu cầu và chính sách cam kết SLA", "Chương 3"],
            ["Hình 4.1", "Giao diện đăng nhập hệ thống và chọn nhanh tài khoản thử nghiệm", "Chương 4"],
            ["Hình 4.2", "Giao diện Dashboard thống kê tổng quan theo loại, trạng thái và thời gian", "Chương 4"],
            ["Hình 4.3", "Giao diện danh sách yêu cầu hỗ trợ, tìm kiếm đa tiêu chí và xuất CSV", "Chương 4"],
            ["Hình 4.4", "Giao diện chi tiết yêu cầu, phân công KTV, chuyển trạng thái và lịch sử", "Chương 4"],
            ["Hình 4.5", "Giao diện quản trị Sao lưu và Phục hồi Website, Cơ sở dữ liệu", "Chương 4"],
            ["Hình 4.6", "Biểu đồ phân bố yêu cầu theo 4 danh mục chuẩn và tỷ lệ trạng thái", "Chương 4"],
            ["Hình 4.7", "Biểu đồ xu hướng số lượng yêu cầu theo 6 tháng (07/2026 – 12/2026)", "Chương 4"],
            ["Hình 4.8", "Biểu đồ phân bố mức độ ưu tiên và khối lượng xử lý theo kỹ thuật viên", "Chương 4"],
            ["Hình 4.9", "Sơ đồ quy trình Sao lưu & Phục hồi Website và CSDL 2 lớp bảo vệ", "Chương 4"],
        ],
        col_widths_cm=[2.4, 11.4, 2.7],
        font_size=11.0,
    )

    # Tóm tắt đồ án
    add_chapter_heading(doc, "TÓM TẮT ĐỒ ÁN", page_break_before=True)
    add_body(
        doc,
        "Trong bối cảnh chuyển đổi số tại các trường đại học và doanh nghiệp hiện nay, số lượng thiết bị công nghệ "
        "thông tin, hệ thống phần mềm học tập, mạng nội bộ và tài khoản người dùng tăng lên nhanh chóng. Tuy nhiên, "
        "công tác tiếp nhận và điều phối xử lý sự cố kỹ thuật ở nhiều đơn vị vẫn còn thực hiện rời rạc qua điện thoại, "
        "tin nhắn hoặc sổ ghi chép, dẫn đến tình trạng thất lạc yêu cầu, chậm trễ phản hồi và thiếu dữ liệu thống kê "
        "đánh giá hiệu suất hỗ trợ."
    )
    add_body(
        doc,
        "Đồ án “Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật” tập trung nghiên cứu, phân tích thiết kế và xây dựng "
        "một ứng dụng web hoàn chỉnh theo kiến trúc 3 tầng hiện đại sử dụng Angular 19 (Frontend SPA), Node.js kết hợp "
        "Express.js (Backend RESTful API) và hệ quản trị cơ sở dữ liệu quan hệ MySQL 8.0 (6 bảng chuẩn hóa 3NF, hỗ trợ "
        "chế độ SQLite dự phòng khi chạy thử nhanh và đóng gói triển khai trọn gói bằng Docker Compose)."
    )
    add_body(
        doc,
        "Hệ thống hiện thực đầy đủ các nghiệp vụ cốt lõi: tiếp nhận yêu cầu sự cố kèm tệp đính kèm; phân loại theo 4 nhóm "
        "(Phần mềm, Phần cứng, Mạng, Tài khoản); quản lý 4 mức độ ưu tiên gắn cơ chế tự động tính hạn cam kết SLA "
        "(Khẩn cấp 2 giờ, Cao 8 giờ, Trung bình 24 giờ, Thấp 72 giờ); phân công kỹ thuật viên phụ trách; theo dõi chặt chẽ "
        "luồng trạng thái Tiếp nhận → Đang xử lý → Hoàn thành → Đã đóng kèm nhật ký lịch sử; tìm kiếm lọc đa tiêu chí, "
        "xuất báo cáo CSV và Dashboard thống kê trực quan theo loại, trạng thái, thời gian; đặc biệt tích hợp giải pháp "
        "sao lưu và phục hồi Website cùng CSDL 2 lớp (trực tiếp trên giao diện Quản trị và tự động hóa qua PowerShell kèm "
        "kiểm tra toàn vẹn SHA-256)."
    )
    add_body(
        doc,
        f"Kết quả thực nghiệm trên tập dữ liệu {stats['total_tickets']} yêu cầu hỗ trợ kỹ thuật và {stats['total_users']} "
        f"tài khoản thuộc 3 vai trò (Quản trị viên, Kỹ thuật viên, Người dùng) cho thấy ứng dụng vận hành ổn định, đạt "
        f"{stats['api_tests_passed']}/{stats['api_tests_total']} ca kiểm thử tích hợp tự động (100%), thời gian xử lý trung "
        f"bình đạt {stats['avg_resolution_hours']} giờ với tỷ lệ tuân thủ SLA {stats['sla_compliance_rate']}%, và kịch bản "
        f"sao lưu – mô phỏng xóa dữ liệu – phục hồi khôi phục nguyên vẹn 100% dữ liệu."
    )


def build_intro_and_ch1_ch2(doc: Document, stats: Dict) -> None:
    # Section 4: Nội dung chính — đánh số trang Ả-rập bắt đầu từ 1
    sec4 = doc.add_section(WD_SECTION.NEW_PAGE)
    setup_section_margins(sec4)
    set_page_number_format(sec4, num_fmt="decimal", start=1)
    add_page_number_footer(sec4)

    # =========================================================================
    # MỞ ĐẦU
    # =========================================================================
    add_chapter_heading(doc, "MỞ ĐẦU", page_break_before=False)

    add_h2(doc, "1. Lý do chọn đề tài")
    add_body(
        doc,
        "Sự phát triển mạnh mẽ của hạ tầng công nghệ thông tin trong các cơ sở giáo dục đại học và tổ chức hiện đại "
        "khiến mọi hoạt động giảng dạy, học tập, quản lý đào tạo và vận hành văn phòng đều phụ thuộc chặt chẽ vào hệ thống "
        "máy tính, thiết bị trình chiếu, hạ tầng mạng Wi-Fi/LAN, phần mềm chuyên ngành và tài khoản số. Khi xảy ra sự cố "
        "như mất kết nối mạng phòng máy thực hành, máy chiếu giảng đường không lên tín hiệu, lỗi phần mềm quản lý hay quên "
        "mật khẩu tài khoản sinh viên, yêu cầu đặt ra là bộ phận kỹ thuật phải tiếp nhận kịp thời, đánh giá đúng mức độ "
        "khẩn cấp và điều phối đúng nhân sự có chuyên môn khắc phục nhanh nhất."
    )
    add_body(
        doc,
        "Trên thực tế, nhiều đơn vị vẫn đang tiếp nhận yêu cầu hỗ trợ theo cách thủ công thông qua gọi điện trực tiếp, "
        "nhắn tin qua các nhóm chat hoặc gửi email tự do. Cách làm này tồn tại nhiều bất cập rõ rệt: thông tin sự cố "
        "thường thiếu đồng nhất (không rõ vị trí, mức ưu tiên hay ảnh chụp lỗi), dễ bị trôi tin hoặc bỏ sót khi số lượng "
        "yêu cầu tăng đột biến vào đầu học kỳ, người gửi không biết yêu cầu của mình đã có ai tiếp nhận hay chưa, còn "
        "người quản lý thiếu công cụ thống kê số liệu theo loại sự cố, thời gian hay hiệu suất của từng kỹ thuật viên."
    )
    add_body(
        doc,
        "Xuất phát từ nhu cầu thực tiễn đó, cùng với định hướng rèn luyện kỹ năng phát triển ứng dụng web full-stack "
        "bằng bộ công nghệ hiện đại gồm Angular, Node.js, Express.js và MySQL, tôi lựa chọn thực hiện đề tài "
        "“Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật” nhằm chuẩn hóa toàn bộ quy trình tiếp nhận, phân loại, "
        "điều phối xử lý, thống kê báo cáo và đảm bảo an toàn dữ liệu thông qua cơ chế sao lưu – phục hồi hệ thống."
    )

    add_h2(doc, "2. Mục tiêu nghiên cứu")
    add_body(doc, "Đề tài hướng tới hoàn thành các mục tiêu cụ thể, có thể kiểm chứng định lượng sau đây:")
    add_bullet(
        doc,
        "Nghiên cứu quy trình nghiệp vụ IT Helpdesk và cơ sở lý thuyết công nghệ: ",
        "Hệ thống hóa quy trình quản lý sự cố theo chuẩn ITSM/ITIL, làm chủ kiến trúc ứng dụng web 3 tầng với "
        "Angular (SPA), Node.js/Express.js (RESTful API), MySQL (CSDL quan hệ 3NF), bảo mật JWT/RBAC và kỹ thuật sao lưu – phục hồi."
    )
    add_bullet(
        doc,
        "Thiết kế và xây dựng hoàn chỉnh Website quản lý yêu cầu hỗ trợ kỹ thuật: ",
        "Đáp ứng đầy đủ chức năng: gửi yêu cầu hỗ trợ kèm ảnh đính kèm; phân loại theo 4 nhóm (Phần mềm, Phần cứng, "
        "Mạng, Tài khoản); quản lý mức độ ưu tiên gắn hạn SLA; phân công kỹ thuật viên; cập nhật trạng thái Tiếp nhận → "
        "Đang xử lý → Hoàn thành kèm bình luận và nhật ký lịch sử; tìm kiếm lọc đa tiêu chí, xuất CSV và Dashboard thống kê."
    )
    add_bullet(
        doc,
        "Xây dựng giải pháp sao lưu và phục hồi Website, Cơ sở dữ liệu: ",
        "Triển khai đồng thời cơ chế sao lưu/phục hồi 1-click trên giao diện quản trị (.sql/.json) và bộ script tự động "
        "hóa PowerShell đóng gói mã nguồn + dump MySQL có kiểm chứng mã băm SHA-256."
    )
    add_bullet(
        doc,
        "Kiểm thử, đánh giá và đóng gói triển khai: ",
        "Xây dựng bộ kiểm thử tự động tích hợp xác minh toàn bộ nghiệp vụ API (đạt 100% ca kiểm thử), đóng gói Docker "
        "Compose giúp dễ dàng cài đặt và vận hành trên mọi máy tính."
    )

    add_h2(doc, "3. Đối tượng và phạm vi nghiên cứu")
    add_bullet(
        doc,
        "Đối tượng nghiên cứu: ",
        "Quy trình nghiệp vụ tiếp nhận, phân loại, phân công, xử lý và thống kê yêu cầu hỗ trợ kỹ thuật (IT Helpdesk "
        "Ticketing); các công nghệ phát triển web Angular 19, TypeScript, Node.js, Express.js, MySQL 8.0, JWT, RBAC "
        "và kỹ thuật sao lưu – phục hồi hệ thống."
    )
    add_bullet(
        doc,
        "Phạm vi nghiên cứu và ứng dụng: ",
        "Xây dựng phiên bản ứng dụng web quản lý yêu cầu hỗ trợ kỹ thuật mô phỏng bối cảnh vận hành tại một trường "
        "đại học / tổ chức cỡ vừa (Trường Kỹ thuật và Công nghệ – Đại học Trà Vinh) phục vụ 3 nhóm đối tượng: "
        "Người dùng cuối (sinh viên, giảng viên, cán bộ), Kỹ thuật viên hỗ trợ và Quản trị viên hệ thống. Tập dữ liệu "
        "thử nghiệm gồm 36 phiếu yêu cầu trải đều 6 tháng, 4 danh mục chuẩn và 8 tài khoản thử nghiệm."
    )

    add_h2(doc, "4. Phương pháp nghiên cứu")
    add_bullet(
        doc,
        "Phương pháp nghiên cứu lý thuyết và khảo sát: ",
        "Thu thập, phân tích tài liệu kỹ thuật chính thống về ITIL Incident Management, Angular, Express.js, MySQL và "
        "so sánh các phần mềm Helpdesk hiện có (osTicket, GLPI, Jira Service Management) để rút ra yêu cầu thiết kế phù hợp."
    )
    add_bullet(
        doc,
        "Phương pháp phân tích và thiết kế hướng đối tượng (UML/ERD): ",
        "Xây dựng sơ đồ Use Case, kiến trúc 3 tầng, sơ đồ thực thể kết hợp ERD chuẩn 3NF, biểu đồ tuần tự và sơ đồ chuyển "
        "trạng thái trước khi lập trình."
    )
    add_bullet(
        doc,
        "Phương pháp thực nghiệm và kiểm thử phần mềm: ",
        "Lập trình theo mô hình phát triển lặp (Iterative Development), kiểm thử tích hợp tự động toàn bộ REST API, "
        "kiểm thử giao diện trực quan trên trình duyệt và thực nghiệm kịch bản giả lập mất dữ liệu – phục hồi toàn vẹn."
    )

    # =========================================================================
    # CHƯƠNG 1. TỔNG QUAN
    # =========================================================================
    add_chapter_heading(doc, "CHƯƠNG 1. TỔNG QUAN", page_break_before=True)

    add_h2(doc, "1.1. Bối cảnh và thực trạng công tác hỗ trợ kỹ thuật")
    add_body(
        doc,
        "Tại các trường đại học hiện đại, hạ tầng công nghệ thông tin bao phủ hàng chục phòng máy thực hành, "
        "hàng trăm phòng học trang bị máy chiếu, hệ thống mạng không dây khuôn viên, cổng thông tin đào tạo, "
        "hệ thống học trực tuyến (LMS) cùng hàng nghìn tài khoản email và học tập của sinh viên, giảng viên. "
        "Mỗi ngày, trung tâm công nghệ thông tin tiếp nhận nhiều yêu cầu hỗ trợ với tính chất rất đa dạng: từ sự cố "
        "khẩn cấp như lỗi máy chủ thi trực tuyến, mất kết nối mạng diện rộng cho đến các yêu cầu thường nhật như "
        "cài đặt phần mềm học tập, thay bàn phím chuột hỏng hay cấp lại mật khẩu tài khoản."
    )
    add_body(
        doc,
        "Khảo sát thực trạng tại nhiều đơn vị chưa triển khai hệ thống quản lý yêu cầu tập trung cho thấy quy trình "
        "hỗ trợ kỹ thuật truyền thống thường gặp năm nhóm hạn chế lớn:"
    )
    add_bullet(
        doc,
        "Phân tán kênh tiếp nhận: ",
        "Người dùng báo lỗi qua nhiều kênh rời rạc (gọi điện thoại, nhắn tin Zalo/Messenger, gặp trực tiếp hoặc gửi email), "
        "khiến thông tin không được lưu vết tập trung và rất dễ bỏ sót khi kỹ thuật viên đang bận xử lý sự cố khác."
    )
    add_bullet(
        doc,
        "Thiếu phân loại và thứ tự ưu tiên rõ ràng: ",
        "Các sự cố ảnh hưởng trực tiếp tới lớp học hoặc kỳ thi không được tách biệt tự động với yêu cầu cài đặt thông "
        "thường, dẫn đến việc phân bổ nhân lực chưa tối ưu và ảnh hưởng đến chất lượng phục vụ."
    )
    add_bullet(
        doc,
        "Khó minh bạch tiến độ xử lý: ",
        "Người gửi yêu cầu không thể chủ động tra cứu trạng thái phiếu (đã tiếp nhận chưa, ai phụ trách, khi nào xong), "
        "buộc phải gọi điện hỏi lại nhiều lần gây gián đoạn công việc của đội ngũ kỹ thuật."
    )
    add_bullet(
        doc,
        "Thiếu dữ liệu thống kê phục vụ quản trị: ",
        "Ban lãnh đạo gặp khó khăn khi cần tổng hợp số lượng sự cố theo từng nhóm (phần mềm, phần cứng, mạng, tài khoản), "
        "xu hướng phát sinh theo tháng hoặc khối lượng công việc hoàn thành của từng kỹ thuật viên."
    )
    add_bullet(
        doc,
        "Rủi ro mất mát dữ liệu vận hành: ",
        "Khi lưu trữ rời rạc bằng tệp bảng tính cá nhân mà không có cơ chế sao lưu định kỳ và kiểm chứng toàn vẹn, "
        "một sự cố ổ cứng hoặc thao tác xóa nhầm có thể làm mất toàn bộ lịch sử bảo trì thiết bị."
    )

    add_h2(doc, "1.2. Tổng quan về hệ thống IT Helpdesk và chuẩn nghiệp vụ ITSM/ITIL")
    add_body(
        doc,
        "Hệ thống quản lý yêu cầu hỗ trợ kỹ thuật (IT Helpdesk System hay Issue Tracking System) là thành phần trung tâm "
        "trong quản lý dịch vụ công nghệ thông tin (ITSM – IT Service Management). Theo bộ khung thực hành tốt nhất "
        "ITIL v4 (Information Technology Infrastructure Library) [1], mỗi sự cố hoặc yêu cầu hỗ trợ của người dùng được "
        "chuẩn hóa thành một “phiếu yêu cầu” (Ticket) mang mã định danh duy nhất và đi qua vòng đời quản lý khép kín gồm "
        "các giai đoạn: Ghi nhận (Logging) → Phân loại (Categorization) → Xác định ưu tiên (Prioritization) → Phân công "
        "(Assignment) → Chẩn đoán & Khắc phục (Investigation & Resolution) → Đóng phiếu & Thống kê (Closure & Reporting)."
    )
    add_body(
        doc,
        "Một khái niệm cốt lõi đi kèm với hệ thống IT Helpdesk hiện đại là Cam kết mức độ dịch vụ (SLA – Service Level "
        "Agreement). SLA quy định khung thời gian mục tiêu tối đa để bộ phận kỹ thuật phản hồi và xử lý dứt điểm sự cố "
        "dựa trên mức độ ưu tiên. Việc tích hợp tự động tính hạn SLA ngay tại thời điểm người dùng gửi yêu cầu giúp đội "
        "ngũ kỹ thuật ưu tiên đúng việc quan trọng, đồng thời cung cấp thước đo khách quan về hiệu suất vận hành."
    )

    add_h2(doc, "1.3. Khảo sát và so sánh các hệ thống tương tự hiện nay")
    add_body(
        doc,
        "Trước khi đề xuất kiến trúc giải pháp, đề tài tiến hành khảo sát ba giải pháp quản lý yêu cầu hỗ trợ kỹ thuật "
        "tiêu biểu đang được sử dụng rộng rãi trên thị trường và so sánh với hệ thống TVU IT Helpdesk do đề tài xây dựng "
        "(Bảng 1.1)."
    )
    add_styled_table(
        doc,
        caption="Bảng 1.1. So sánh các hệ thống quản lý yêu cầu hỗ trợ kỹ thuật phổ biến",
        headers=["Tiêu chí so sánh", "osTicket", "GLPI", "Jira Service Mgmt", "TVU IT Helpdesk (Đề xuất)"],
        rows=[
            ["Mô hình triển khai", "Mã nguồn mở (PHP/MySQL)", "Mã nguồn mở (PHP/MySQL)", "Thương mại SaaS (Cloud)", "Mã nguồn mở (Angular/Node/MySQL)"],
            ["Chi phí bản quyền", "Miễn phí", "Miễn phí (plugin trả phí)", "Trả phí theo số KTV/tháng", "Miễn phí, làm chủ 100% mã nguồn"],
            ["Giao diện & trải nghiệm", "Truyền thống, cần tùy biến", "Nhiều menu phức tạp", "Hiện đại nhưng nặng cấu hình", "SPA hiện đại, thuần Việt, trực quan"],
            ["Phân loại & SLA", "Hỗ trợ cơ bản", "Hỗ trợ đầy đủ", "Rất mạnh, cấu hình phức tạp", "4 danh mục chuẩn + SLA tự động"],
            ["Thống kê & xuất báo cáo", "Hạn chế ở bản miễn phí", "Đầy đủ qua plugin", "Mạnh (bản trả phí)", "Dashboard tích hợp + Xuất CSV"],
            ["Sao lưu & Phục hồi tích hợp", "Thao tác dòng lệnh thủ công", "Thao tác dòng lệnh thủ công", "Phụ thuộc nhà cung cấp Cloud", "2 lớp: Web UI 1-click + Script SHA256"],
            ["Độ phù hợp quy mô trường/đơn vị vừa", "Trung bình", "Khá phức tạp để tùy chỉnh", "Chi phí cao", "Rất cao, gọn nhẹ, dễ triển khai Docker"],
        ],
        col_widths_cm=[3.3, 3.1, 3.1, 3.3, 3.7],
        font_size=10.5,
    )
    add_body(
        doc,
        "Từ kết quả phân tích ở Bảng 1.1 có thể thấy: các hệ thống thương mại như Jira Service Management có chi phí "
        "duy trì cao và phụ thuộc hạ tầng đám mây bên ngoài; các phần mềm mã nguồn mở như GLPI hay osTicket tuy miễn phí "
        "nhưng giao diện cũ, nhiều tính năng thừa gây rối cho người dùng cuối và không tích hợp sẵn công cụ sao lưu – "
        "phục hồi trực quan cho quản trị viên. Do đó, việc xây dựng một Website quản lý yêu cầu hỗ trợ kỹ thuật tinh gọn, "
        "thuần tiếng Việt, thiết kế theo kiến trúc tách biệt Frontend Angular và Backend Express.js/MySQL là hoàn toàn cần "
        "thiết và khả thi."
    )

    # =========================================================================
    # CHƯƠNG 2. CƠ SỞ LÝ THUYẾT
    # =========================================================================
    add_chapter_heading(doc, "CHƯƠNG 2. CƠ SỞ LÝ THUYẾT", page_break_before=True)

    add_h2(doc, "2.1. Kiến trúc ứng dụng Web hiện đại (SPA và RESTful API)")
    add_body(
        doc,
        "Khác với mô hình ứng dụng web truyền thống (Server-Side Rendering cổ điển) phải tải lại toàn bộ trang HTML "
        "mỗi khi người dùng chuyển trang hoặc lọc dữ liệu, kiến trúc ứng dụng đơn trang (SPA – Single Page Application) "
        "tách biệt rõ ràng giữa tầng giao diện (Frontend) và tầng xử lý dữ liệu (Backend) [2]. Trình duyệt chỉ tải khung "
        "ứng dụng JavaScript một lần duy nhất; mọi tương tác nghiệp vụ như tìm kiếm phiếu, phân công kỹ thuật viên hay "
        "chuyển trạng thái đều giao tiếp bất đồng bộ với máy chủ thông qua giao diện lập trình ứng dụng chuẩn RESTful API "
        "sử dụng định dạng JSON gọn nhẹ."
    )
    add_body(
        doc,
        "Kiến trúc REST (Representational State Transfer) [5] định nghĩa bốn nguyên tắc thiết kế cốt lõi được áp dụng "
        "xuyên suốt trong đồ án: (1) Định danh tài nguyên rõ ràng bằng URI (ví dụ `/api/tickets`, `/api/users`, "
        "`/api/stats/overview`, `/api/backups`); (2) Sử dụng đúng ngữ nghĩa phương thức HTTP (`GET` để truy vấn, `POST` "
        "để tạo mới, `PATCH` để cập nhật cục bộ trạng thái/phân công, `DELETE` để xóa); (3) Phi trạng thái (Stateless) "
        "nhờ đính kèm mã xác thực JWT trong từng yêu cầu; và (4) Trả về mã trạng thái HTTP chuẩn hóa (`200 OK`, "
        "`201 Created`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`)."
    )

    add_h2(doc, "2.2. Khung phát triển Frontend Angular và TypeScript")
    add_body(
        doc,
        "Angular là khung phát triển ứng dụng web mã nguồn mở do Google phát triển và duy trì, sử dụng ngôn ngữ "
        "TypeScript với hệ thống kiểm tra kiểu tĩnh chặt chẽ [6]. Từ phiên bản Angular 17 đến Angular 19, khung phát "
        "triển này được cải tiến mạnh mẽ với kiến trúc Standalone Components (không cần khai báo NgModule cồng kềnh), "
        "cơ chế quản lý trạng thái phản ứng Angular Signals cho tốc độ cập nhật giao diện tối ưu, cú pháp luồng điều "
        "khiển mới (`@if`, `@for`, `@empty`) ngắn gọn và bộ biên dịch ứng dụng dựa trên esbuild cực nhanh."
    )
    add_styled_table(
        doc,
        caption="Bảng 2.1. So sánh Angular với các khung phát triển giao diện Frontend phổ biến",
        headers=["Đặc điểm kỹ thuật", "Angular 19", "React", "Vue.js"],
        rows=[
            ["Bản chất", "Framework toàn diện (Batteries-included)", "Thư viện xây dựng UI", "Framework tiến hóa (Progressive)"],
            ["Ngôn ngữ mặc định", "TypeScript (kiểu tĩnh chặt chẽ)", "JavaScript / TypeScript tùy chọn", "JavaScript / TypeScript tùy chọn"],
            ["Định tuyến & HTTP", "Tích hợp sẵn Router, HttpClient, Guards", "Cần cài thêm thư viện ngoài", "Cài thêm Vue Router, Axios"],
            ["Phù hợp hệ thống quản trị", "Rất cao — cấu trúc chuẩn hóa, dễ bảo trì", "Cao — linh hoạt nhưng phân mảnh", "Cao — học nhanh, gọn nhẹ"],
        ],
        col_widths_cm=[3.8, 4.4, 4.1, 4.2],
        font_size=10.8,
    )
    add_body(
        doc,
        "Trong đề tài này, Angular 19 phát huy ưu thế vượt trội cho bài toán hệ thống quản trị doanh nghiệp nhờ bộ công cụ "
        "tích hợp đồng bộ: `Router` kết hợp `CanActivateFn` (`authGuard`, `adminGuard`) bảo vệ tuyến đường theo vai trò; "
        "`HttpInterceptorFn` tự động gắn tiêu đề `Authorization: Bearer <token>` vào mọi yêu cầu API; `FormsModule` hỗ trợ "
        "ràng buộc dữ liệu hai chiều cho biểu mẫu lọc và cập nhật phiếu; và `Angular Signals` giữ trạng thái người dùng "
        "cũng như thông báo Toast đồng bộ tức thì trên toàn giao diện."
    )

    add_h2(doc, "2.3. Nền tảng Backend Node.js và Express.js")
    add_body(
        doc,
        "Node.js là môi trường thực thi JavaScript phía máy chủ xây dựng trên động cơ V8 của Google Chrome, nổi bật "
        "với mô hình xử lý vào/ra bất đồng bộ không chặn (Non-blocking I/O) dựa trên vòng lặp sự kiện (Event Loop) [3]. "
        "Nhờ sử dụng chung hệ sinh thái JavaScript/TypeScript giữa Frontend và Backend, nhóm phát triển có thể đồng nhất "
        "cấu trúc dữ liệu JSON, rút ngắn thời gian hiện thực và đạt hiệu năng xử lý đồng thời cao đối với các ứng dụng "
        "hướng truy vấn API."
    )
    add_body(
        doc,
        "Express.js là framework web tối giản, linh hoạt và phổ biến nhất trong hệ sinh thái Node.js [8]. Kiến trúc "
        "trung tâm của Express.js xoay quanh chuỗi hàm trung gian (Middleware Pipeline): mỗi yêu cầu HTTP đi qua tuần tự "
        "các lớp xử lý CORS, phân tích thân JSON (`express.json`), xử lý tệp tải lên (`multer`), xác thực JWT "
        "(`requireAuth`), kiểm tra quyền hạn (`requireRole`), xử lý nghiệp vụ định tuyến (`Router`) và kết thúc tại "
        "middleware bắt lỗi tập trung. Thiết kế phân tầng này giúp mã nguồn rõ ràng, dễ mở rộng và kiểm thử độc lập."
    )

    add_h2(doc, "2.4. Hệ quản trị cơ sở dữ liệu quan hệ MySQL và chuẩn hóa 3NF")
    add_body(
        doc,
        "MySQL là hệ quản trị cơ sở dữ liệu quan hệ (RDBMS) mã nguồn mở hàng đầu thế giới, hỗ trợ đầy đủ giao dịch "
        "tuân thủ thuộc tính ACID (Atomicity, Consistency, Isolation, Durability) thông qua bộ máy lưu trữ InnoDB [9]. "
        "Đối với hệ thống quản lý yêu cầu hỗ trợ kỹ thuật, MySQL đặc biệt phù hợp nhờ khả năng ràng buộc toàn vẹn tham "
        "chiếu bằng khóa ngoại (`FOREIGN KEY`), hỗ trợ kiểu liệt kê `ENUM` kiểm soát chặt giá trị trạng thái và mức ưu "
        "tiên, bảng mã `utf8mb4_unicode_ci` lưu trữ chuẩn xác tiếng Việt có dấu, và hệ thống chỉ mục B-Tree tăng tốc "
        "truy vấn tìm kiếm, lọc theo khoảng thời gian và tổng hợp thống kê."
    )
    add_body(
        doc,
        "Thiết kế lược đồ cơ sở dữ liệu của đồ án tuân thủ Dạng chuẩn 3 (3NF – Third Normal Form) [4]: mọi thuộc tính "
        "đều là nguyên tử (1NF), không tồn tại phụ thuộc bộ phận vào khóa chính (2NF) và không có phụ thuộc bắc cầu "
        "giữa các thuộc tính không khóa (3NF). Cụ thể, thông tin người dùng, danh mục sự cố, bình luận, lịch sử chuyển "
        "trạng thái và nhật ký sao lưu được tách thành 6 bảng độc lập liên kết qua khóa ngoại, giúp loại bỏ dư thừa dữ "
        "liệu và ngăn ngừa dị thường khi cập nhật hoặc xóa. Ngoài ra, tầng truy cập CSDL (`db.js`) sử dụng hoàn toàn "
        "truy vấn tham số hóa (Prepared Statements với ký tự `?`) của thư viện `mysql2/promise` nhằm triệt tiêu lỗ hổng "
        "tấn công SQL Injection."
    )

    add_h2(doc, "2.5. Bảo mật xác thực JWT, băm mật khẩu scrypt và phân quyền RBAC")
    add_body(
        doc,
        "Để bảo vệ dữ liệu người dùng và đảm bảo đúng thẩm quyền xử lý nghiệp vụ, hệ thống áp dụng kết hợp ba cơ chế "
        "an toàn thông tin chuẩn mực:"
    )
    add_bullet(
        doc,
        "Băm mật khẩu bằng thuật toán scrypt [10]: ",
        "Mật khẩu không bao giờ được lưu dạng văn bản thuần trong CSDL. Hệ thống sử dụng hàm dẫn xuất khóa `scrypt` "
        "tích hợp trong mô-đun `crypto` của Node.js kết hợp chuỗi muối ngẫu nhiên 16 byte (Salt) cho từng tài khoản và "
        "so sánh bằng `crypto.timingSafeEqual` để chống tấn công đoán thời gian (Timing Attack) và tấn công bảng cầu vồng."
    )
    add_bullet(
        doc,
        "Xác thực phi trạng thái bằng JSON Web Token (JWT – RFC 7519) [7]: ",
        "Khi đăng nhập thành công, máy chủ cấp phát chuỗi JWT ký số bằng thuật toán HMAC-SHA256 (`HS256`) gồm 3 phần "
        "`Header.Payload.Signature` chứa mã người dùng, vai trò và thời hạn hiệu lực (`exp`). So sánh cơ chế JWT với "
        "Session Cookie truyền thống được trình bày ở Bảng 2.2."
    )
    add_bullet(
        doc,
        "Kiểm soát truy cập theo vai trò (RBAC – Role-Based Access Control) [12]: ",
        "Mọi tài khoản được gán một trong ba vai trò (`user`, `technician`, `admin`). Quyền truy cập được kiểm soát "
        "kép ở cả tầng giao diện Angular (Route Guards) và tầng API Express.js (`requireRole` middleware) nhằm ngăn "
        "chặn mọi truy cập vượt quyền kể cả khi gọi trực tiếp bằng công cụ bên ngoài."
    )
    add_styled_table(
        doc,
        caption="Bảng 2.2. So sánh cơ chế xác thực Session Cookie và JWT trong ứng dụng SPA",
        headers=["Tiêu chí", "Session Cookie truyền thống", "JSON Web Token (JWT)"],
        rows=[
            ["Lưu trữ trạng thái phiên", "Lưu trên bộ nhớ/CSDL máy chủ (Stateful)", "Phi trạng thái (Stateless), xác minh bằng chữ ký"],
            ["Khả năng mở rộng", "Cần chia sẻ Session Store giữa các node", "Dễ mở rộng ngang, phù hợp REST API & Mobile"],
            ["Phòng chống CSRF", "Cần thêm CSRF Token riêng", "Gửi qua Header Authorization Bearer, miễn nhiễm CSRF mặc định"],
            ["Độ phù hợp Angular SPA", "Cần cấu hình phức tạp khi khác domain", "Tự nhiên, tích hợp gọn qua HTTP Interceptor"],
        ],
        col_widths_cm=[3.8, 6.2, 6.5],
        font_size=10.8,
    )

    add_h2(doc, "2.6. Lý thuyết sao lưu và phục hồi Website, Cơ sở dữ liệu")
    add_body(
        doc,
        "Sao lưu (Backup) và phục hồi (Recovery/Restore) là yêu cầu sống còn trong vận hành hệ thống thông tin nhằm đảm "
        "bảo hai chỉ số quản trị rủi ro quan trọng: RPO (Recovery Point Objective – mức mất mát dữ liệu tối đa chấp nhận "
        "được) và RTO (Recovery Time Objective – thời gian khôi phục hệ thống tối đa) [11]. Đối với một Website có cơ sở "
        "dữ liệu, một chiến lược sao lưu đầy đủ phải bao phủ đồng thời hai thành phần:"
    )
    add_bullet(
        doc,
        "Sao lưu cơ sở dữ liệu (Logical Dump / Snapshot): ",
        "Sử dụng công cụ `mysqldump` của MySQL hoặc dịch vụ xuất tệp SQL/JSON nhất quán chứa toàn bộ câu lệnh "
        "`INSERT` theo đúng thứ tự phụ thuộc khóa ngoại. Khi phục hồi, hệ thống tạm tắt kiểm tra khóa ngoại "
        "(`SET FOREIGN_KEY_CHECKS = 0`), làm sạch dữ liệu lỗi, nạp lại dữ liệu chuẩn từ tệp sao lưu và bật lại ràng buộc."
    )
    add_bullet(
        doc,
        "Sao lưu mã nguồn, tệp cấu hình và tài nguyên Website: ",
        "Đóng gói nén (`.zip`) mã nguồn Backend, Frontend, lược đồ CSDL, tệp cấu hình môi trường và thư mục tệp đính kèm "
        "của người dùng (`uploads/`). Để chống rủi ro tệp sao lưu bị hỏng trong quá trình lưu trữ hoặc truyền tải, mỗi "
        "gói sao lưu được tạo kèm tệp biên bản `manifest.json` lưu mã băm mật mã SHA-256 của từng thành phần để tự động "
        "đối chiếu toàn vẹn trước khi phục hồi."
    )
