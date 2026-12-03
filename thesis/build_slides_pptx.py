"""
Tạo bộ Slide thuyết trình PowerPoint (.pptx) chuẩn 16:9 phục vụ bảo vệ
Thực tập Đồ án Cơ sở ngành – Khoa CNTT – Trường Kỹ thuật và Công nghệ – ĐH Trà Vinh.

Tuân thủ chặt chẽ Phiếu đánh giá TVU (Mục 4):
- Bố cục chuyên nghiệp 16:9, không quá 3 màu chữ trên mỗi slide nội dung:
    + Xanh đậm TVU (#083A8C) cho tiêu đề & nhấn mạnh
    + Xám than đậm (#1E293B) cho nội dung chính
    + Xanh ngọc (#0F766E) cho KPI / điểm nổi bật
- Đa dạng hình thức: thẻ KPI, bảng biểu, sơ đồ UML/ERD/kiến trúc, biểu đồ 300 DPI và ảnh giao diện thực tế
- Nội dung ngắn gọn, dễ đọc từ xa; kèm ghi chú thuyết trình (Speaker Notes) từng slide

Đầu ra:
  thesis/abs/Slide_Bao_cao_Do_an_Quan_ly_yeu_cau_ho_tro_ky_thuat.pptx
"""

from pathlib import Path
from typing import Sequence, Tuple

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

REPO_ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = REPO_ROOT / "scr" / "figures"
OUT_PATH = REPO_ROOT / "thesis" / "abs" / "Slide_Bao_cao_Do_an_Quan_ly_yeu_cau_ho_tro_ky_thuat.pptx"

NAVY = RGBColor(8, 58, 140)       # Màu chữ 1: Xanh TVU
CHARCOAL = RGBColor(30, 41, 59)   # Màu chữ 2: Xám than đậm
TEAL = RGBColor(15, 118, 110)     # Màu chữ 3: Xanh ngọc KPI
WHITE = RGBColor(255, 255, 255)
LIGHT_BG = RGBColor(248, 250, 252)
SOFT_BLUE = RGBColor(219, 234, 254)
SOFT_TEAL = RGBColor(204, 251, 241)
BORDER_GRAY = RGBColor(203, 213, 225)

FONT_MAIN = "Segoe UI"
TOTAL_SLIDES = 15


def set_slide_bg(slide, color: RGBColor) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_notes(slide, text: str) -> None:
    slide.notes_slide.notes_text_frame.text = text.strip()


def add_header_footer(slide, title: str, subtitle: str, page_num: int) -> None:
    set_slide_bg(slide, WHITE)

    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = NAVY
    top_bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.22), Inches(12.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    r = tf.paragraphs[0].add_run()
    r.text = title
    r.font.name = FONT_MAIN
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = NAVY

    if subtitle:
        tbs = slide.shapes.add_textbox(Inches(0.55), Inches(0.72), Inches(12.2), Inches(0.32))
        tfs = tbs.text_frame
        tfs.margin_left = tfs.margin_right = tfs.margin_top = tfs.margin_bottom = 0
        rs = tfs.paragraphs[0].add_run()
        rs.text = subtitle
        rs.font.name = FONT_MAIN
        rs.font.size = Pt(12.5)
        rs.font.color.rgb = TEAL

    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.07), Inches(12.23), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER_GRAY
    line.line.fill.background()

    f_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(7.04), Inches(12.23), Inches(0.015))
    f_line.fill.solid()
    f_line.fill.fore_color.rgb = BORDER_GRAY
    f_line.line.fill.background()

    tb_fl = slide.shapes.add_textbox(Inches(0.55), Inches(7.10), Inches(9.8), Inches(0.3))
    rf = tb_fl.text_frame.paragraphs[0].add_run()
    rf.text = "Đề tài 1: Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật  |  Khoa CNTT – Trường KT&CN – ĐH Trà Vinh"
    rf.font.name = FONT_MAIN
    rf.font.size = Pt(10)
    rf.font.color.rgb = CHARCOAL

    tb_fr = slide.shapes.add_textbox(Inches(11.4), Inches(7.10), Inches(1.38), Inches(0.3))
    pfr = tb_fr.text_frame.paragraphs[0]
    pfr.alignment = PP_ALIGN.RIGHT
    rfr = pfr.add_run()
    rfr.text = f"{page_num} / {TOTAL_SLIDES}"
    rfr.font.name = FONT_MAIN
    rfr.font.size = Pt(10.5)
    rfr.font.bold = True
    rfr.font.color.rgb = NAVY


def add_picture_fit(slide, img_path: Path, left: float, top: float, max_w: float, max_h: float) -> None:
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = max_w / max_h
    if ratio >= box_ratio:
        w = max_w
        h = max_w / ratio
    else:
        h = max_h
        w = max_h * ratio
    x = left + (max_w - w) / 2.0
    y = top + (max_h - h) / 2.0
    slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))


def add_card(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    title: str,
    bullets: Sequence[Tuple[str, str]],
    bg_color: RGBColor = LIGHT_BG,
    title_color: RGBColor = NAVY,
    font_size: float = 13.5,
) -> None:
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.adjustments[0] = 0.04
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.color.rgb = BORDER_GRAY
    shape.line.width = Pt(1)

    tb = slide.shapes.add_textbox(Inches(left + 0.22), Inches(top + 0.16), Inches(width - 0.44), Inches(height - 0.3))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = title
    r0.font.name = FONT_MAIN
    r0.font.size = Pt(15.5)
    r0.font.bold = True
    r0.font.color.rgb = title_color
    p0.space_after = Pt(8)

    for lead, text in bullets:
        p = tf.add_paragraph()
        p.space_after = Pt(5.5)
        r_sym = p.add_run()
        r_sym.text = "• "
        r_sym.font.name = FONT_MAIN
        r_sym.font.size = Pt(font_size)
        r_sym.font.bold = True
        r_sym.font.color.rgb = TEAL

        if lead:
            rl = p.add_run()
            rl.text = lead
            rl.font.name = FONT_MAIN
            rl.font.size = Pt(font_size)
            rl.font.bold = True
            rl.font.color.rgb = CHARCOAL

        rt = p.add_run()
        rt.text = text
        rt.font.name = FONT_MAIN
        rt.font.size = Pt(font_size)
        rt.font.color.rgb = CHARCOAL


def add_kpi_box(slide, left: float, top: float, width: float, height: float, label: str, value: str, sub: str) -> None:
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.adjustments[0] = 0.06
    shape.fill.solid()
    shape.fill.fore_color.rgb = LIGHT_BG
    shape.line.color.rgb = NAVY
    shape.line.width = Pt(1.2)

    tb = slide.shapes.add_textbox(Inches(left + 0.16), Inches(top + 0.14), Inches(width - 0.32), Inches(height - 0.24))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = label
    r1.font.name = FONT_MAIN
    r1.font.size = Pt(12)
    r1.font.bold = True
    r1.font.color.rgb = CHARCOAL

    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(4)
    p2.space_after = Pt(4)
    r2 = p2.add_run()
    r2.text = value
    r2.font.name = FONT_MAIN
    r2.font.size = Pt(28)
    r2.font.bold = True
    r2.font.color.rgb = TEAL

    p3 = tf.add_paragraph()
    p3.alignment = PP_ALIGN.CENTER
    r3 = p3.add_run()
    r3.text = sub
    r3.font.name = FONT_MAIN
    r3.font.size = Pt(11)
    r3.font.color.rgb = NAVY


def add_table(slide, left: float, top: float, width: float, height: float, headers: Sequence[str], rows: Sequence[Sequence[str]], font_size: float = 12.0) -> None:
    tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = tbl_shape.table
    for j, h in enumerate(headers):
        cell = tbl.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = h
        r.font.name = FONT_MAIN
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = WHITE

    for i, row in enumerate(rows):
        bg = WHITE if i % 2 == 0 else LIGHT_BG
        for j, val in enumerate(row):
            cell = tbl.cell(i + 1, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if j > 0 and len(val) > 16 else PP_ALIGN.CENTER
            r = p.add_run()
            r.text = val
            r.font.name = FONT_MAIN
            r.font.size = Pt(font_size - 0.5)
            r.font.bold = (j == 0)
            r.font.color.rgb = NAVY if j == 0 else CHARCOAL


def build_presentation() -> Path:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # SLIDE 1: BÌA CHÍNH
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1, NAVY)
    accent = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.32), Inches(7.5))
    accent.fill.solid()
    accent.fill.fore_color.rgb = TEAL
    accent.line.fill.background()

    add_picture_fit(s1, FIG_DIR / "tvu_logo.png", 0.75, 0.55, 1.55, 1.55)

    tb_org = s1.shapes.add_textbox(Inches(2.5), Inches(0.70), Inches(10.2), Inches(1.2))
    tf_o = tb_org.text_frame
    for idx, txt in enumerate(["TRƯỜNG ĐẠI HỌC TRÀ VINH", "TRƯỜNG KỸ THUẬT VÀ CÔNG NGHỆ — KHOA CÔNG NGHỆ THÔNG TIN", "BÁO CÁO THỰC TẬP ĐỒ ÁN CƠ SỞ NGÀNH"]):
        p = tf_o.paragraphs[0] if idx == 0 else tf_o.add_paragraph()
        r = p.add_run()
        r.text = txt
        r.font.name = FONT_MAIN
        r.font.size = Pt(14 if idx < 2 else 16)
        r.font.bold = True
        r.font.color.rgb = WHITE if idx < 2 else SOFT_TEAL

    tb_t = s1.shapes.add_textbox(Inches(0.85), Inches(2.55), Inches(11.8), Inches(2.1))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True
    p1 = tf_t.paragraphs[0]
    r1 = p1.add_run()
    r1.text = "THIẾT KẾ WEBSITE QUẢN LÝ YÊU CẦU\nHỖ TRỢ KỸ THUẬT"
    r1.font.name = FONT_MAIN
    r1.font.size = Pt(34)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    p2 = tf_t.add_paragraph()
    p2.space_before = Pt(10)
    r2 = p2.add_run()
    r2.text = "Đề tài số 1  |  Angular 19 · Node.js · Express.js · MySQL 8.0 · Docker"
    r2.font.name = FONT_MAIN
    r2.font.size = Pt(16)
    r2.font.color.rgb = SOFT_BLUE

    tb_m = s1.shapes.add_textbox(Inches(0.85), Inches(5.15), Inches(11.6), Inches(1.8))
    tf_m = tb_m.text_frame
    for idx, line in enumerate([
        "Sinh viên thực hiện: [Họ và tên sinh viên]   |   MSSV: [Mã số sinh viên]   |   Lớp: [Mã lớp]",
        "Giảng viên hướng dẫn: ThS. Nguyễn Nhứt Lam",
        "Vĩnh Long, năm 2026",
    ]):
        p = tf_m.paragraphs[0] if idx == 0 else tf_m.add_paragraph()
        p.space_after = Pt(6)
        r = p.add_run()
        r.text = line
        r.font.name = FONT_MAIN
        r.font.size = Pt(15 if idx < 2 else 13.5)
        r.font.bold = (idx == 1)
        r.font.color.rgb = WHITE
    add_notes(s1, "Kính chào quý Thầy Cô trong Hội đồng. Em xin trình bày báo cáo Thực tập Đồ án Cơ sở ngành với Đề tài 1: Thiết kế Website quản lý yêu cầu hỗ trợ kỹ thuật, do ThS. Nguyễn Nhứt Lam hướng dẫn.")

    # SLIDE 2: NỘI DUNG TRÌNH BÀY
    s2 = prs.slides.add_slide(blank)
    add_header_footer(s2, "Nội dung trình bày", "Bố cục báo cáo gồm 5 phần chính", 2)
    items = [
        ("01", "Đặt vấn đề & Mục tiêu", "Thực trạng hỗ trợ kỹ thuật thủ công, mục tiêu và phạm vi đề tài."),
        ("02", "Cơ sở lý thuyết & Công nghệ", "Kiến trúc SPA/REST, Angular 19, Express.js, MySQL 3NF, JWT/RBAC, SLA."),
        ("03", "Phân tích & Thiết kế hệ thống", "Use Case, Kiến trúc 3 tầng, ERD 6 bảng, Biểu đồ tuần tự và 20 REST API."),
        ("04", "Kết quả xây dựng & Thực nghiệm", "Giao diện thực tế, thống kê 36 phiếu, kiểm thử 10/10 và Sao lưu – Phục hồi."),
        ("05", "Kết luận & Hướng phát triển", "Đánh giá kết quả đạt được, hạn chế và lộ trình mở rộng tương lai."),
    ]
    for idx, (num, tit, desc) in enumerate(items):
        y = 1.35 + idx * 1.08
        box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(y), Inches(11.7), Inches(0.90))
        box.adjustments[0] = 0.08
        box.fill.solid()
        box.fill.fore_color.rgb = LIGHT_BG
        box.line.color.rgb = BORDER_GRAY
        badge = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.95), Inches(y + 0.14), Inches(0.82), Inches(0.62))
        badge.fill.solid()
        badge.fill.fore_color.rgb = NAVY if idx % 2 == 0 else TEAL
        badge.line.fill.background()
        p_b = badge.text_frame.paragraphs[0]
        p_b.alignment = PP_ALIGN.CENTER
        rb = p_b.add_run()
        rb.text = num
        rb.font.name = FONT_MAIN
        rb.font.size = Pt(18)
        rb.font.bold = True
        rb.font.color.rgb = WHITE

        tb = s2.shapes.add_textbox(Inches(1.98), Inches(y + 0.10), Inches(10.3), Inches(0.72))
        tf = tb.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        rt = pt.add_run()
        rt.text = tit
        rt.font.name = FONT_MAIN
        rt.font.size = Pt(16)
        rt.font.bold = True
        rt.font.color.rgb = NAVY
        pd = tf.add_paragraph()
        rd = pd.add_run()
        rd.text = desc
        rd.font.name = FONT_MAIN
        rd.font.size = Pt(13)
        rd.font.color.rgb = CHARCOAL
    add_notes(s2, "Bài báo cáo gồm 5 phần: Đặt vấn đề, Cơ sở công nghệ, Phân tích thiết kế, Kết quả thực nghiệm – sao lưu phục hồi, và Kết luận.")

    # SLIDE 3: ĐẶT VẤN ĐỀ & MỤC TIÊU
    s3 = prs.slides.add_slide(blank)
    add_header_footer(s3, "1. Đặt vấn đề & Mục tiêu đề tài", "Chuẩn hóa quy trình tiếp nhận và điều phối hỗ trợ kỹ thuật", 3)
    add_card(s3, 0.55, 1.32, 5.95, 5.4, "Bất cập của quy trình hỗ trợ thủ công", [
        ("Kênh tiếp nhận phân tán: ", "Báo lỗi qua điện thoại, Zalo, email dễ thất lạc và thiếu thông tin vị trí/ảnh lỗi."),
        ("Không phân loại & ưu tiên: ", "Sự cố khẩn cấp (phòng thi, mất mạng) bị trộn lẫn với yêu cầu thông thường."),
        ("Thiếu minh bạch tiến độ: ", "Người gửi không biết ai đang xử lý và thời hạn hoàn thành (SLA)."),
        ("Thiếu số liệu thống kê: ", "Khó tổng hợp theo loại sự cố, trạng thái, thời gian hay hiệu suất kỹ thuật viên."),
        ("Rủi ro mất dữ liệu: ", "Chưa có cơ chế sao lưu – phục hồi đồng bộ cả Website và CSDL."),
    ])
    add_card(s3, 6.80, 1.32, 5.98, 5.4, "Mục tiêu giải quyết của Đề tài 1", [
        ("Tiếp nhận & Phân loại chuẩn: ", "Gửi phiếu kèm ảnh đính kèm theo 4 nhóm: Phần mềm, Phần cứng, Mạng, Tài khoản."),
        ("Ưu tiên & Điều phối SLA: ", "4 mức ưu tiên (2h / 8h / 24h / 72h), phân công KTV và cập nhật trạng thái chặt chẽ."),
        ("Tìm kiếm & Thống kê trực quan: ", "Lọc đa tiêu chí, xuất báo cáo CSV, Dashboard biểu đồ đa chiều."),
        ("Sao lưu & Phục hồi 2 lớp: ", "Web Admin 1-click (.sql/.json) + PowerShell Script kiểm chứng SHA-256."),
        ("Công nghệ chuẩn hiện đại: ", "Angular 19 + Node.js/Express.js + MySQL 8.0 + Docker Compose."),
    ], bg_color=SOFT_BLUE, title_color=NAVY)
    add_notes(s3, "Trình bày ngắn gọn 5 bất cập thực tiễn và 5 mục tiêu cụ thể tương ứng đúng mô tả Đề tài 1.")

    # SLIDE 4: CÔNG NGHỆ & NGĂN XẾP KỸ THUẬT
    s4 = prs.slides.add_slide(blank)
    add_header_footer(s4, "2. Công nghệ & Kiến trúc lựa chọn", "Full-Stack JavaScript/TypeScript kết hợp MySQL 8.0", 4)
    add_table(s4, 0.55, 1.35, 12.23, 5.3,
              ["Tầng hệ thống", "Công nghệ sử dụng", "Ưu điểm & Vai trò trong đồ án"],
              [
                  ["Frontend (SPA)", "Angular 19 + TypeScript 5.7", "Standalone Components, Signals, Route Guards, HTTP Interceptor; gói build gọn 100,19 kB."],
                  ["Backend (REST API)", "Node.js + Express.js + Multer", "Non-blocking I/O, 20 RESTful endpoints, upload ảnh chụp lỗi, xử lý SLA và xuất CSV."],
                  ["Cơ sở dữ liệu", "MySQL 8.0 (InnoDB) / SQLite Demo", "6 bảng chuẩn hóa 3NF, UTF8mb4 tiếng Việt, khóa ngoại, Prepared Statements chống SQLi."],
                  ["Bảo mật & Phân quyền", "scrypt + JWT (HS256) + RBAC", "Băm mật khẩu kèm salt, xác thực phi trạng thái, phân quyền 3 vai trò Admin/KTV/User."],
                  ["Sao lưu & Triển khai", "mysqldump + PowerShell + Docker", "Sao lưu 2 lớp có kiểm chứng SHA-256; đóng gói 3 container Docker Compose chạy tức thì."],
              ], font_size=13.0)
    add_notes(s4, "Giải thích lý do chọn Angular 19, Node.js/Express.js và MySQL theo đúng định hướng công nghệ của đề tài.")

    # SLIDE 5: SƠ ĐỒ USE CASE & PHÂN QUYỀN
    s5 = prs.slides.add_slide(blank)
    add_header_footer(s5, "3.1. Mô hình Use Case & Phân quyền RBAC", "3 nhóm tác nhân: Người dùng, Kỹ thuật viên và Quản trị viên", 5)
    add_picture_fit(s5, FIG_DIR / "fig_3_1_usecase.png", 0.55, 1.25, 12.23, 5.6)
    add_notes(s5, "Sơ đồ Use Case bao quát 10 nhóm chức năng cốt lõi phân chia rõ ràng theo 3 vai trò người dùng.")

    # SLIDE 6: KIẾN TRÚC 3 TẦNG
    s6 = prs.slides.add_slide(blank)
    add_header_footer(s6, "3.2. Kiến trúc hệ thống 3 tầng", "Tách biệt tầng Trình diễn – Nghiệp vụ API – Dữ liệu & Hạ tầng", 6)
    add_picture_fit(s6, FIG_DIR / "fig_3_2_architecture.png", 0.55, 1.25, 12.23, 5.6)
    add_notes(s6, "Nhấn mạnh luồng giao tiếp HTTPS JSON kèm JWT giữa Angular và Express, cùng Prepared Statements tới MySQL.")

    # SLIDE 7: THIẾT KẾ CSDL MYSQL (ERD)
    s7 = prs.slides.add_slide(blank)
    add_header_footer(s7, "3.3. Thiết kế Cơ sở dữ liệu MySQL (6 bảng chuẩn 3NF)", "Đảm bảo toàn vẹn khóa ngoại, chỉ mục tối ưu và lưu vết đầy đủ", 7)
    add_picture_fit(s7, FIG_DIR / "fig_3_3_erd.png", 0.55, 1.22, 12.23, 5.65)
    add_notes(s7, "Cơ sở dữ liệu gồm 6 bảng: users, categories, tickets, ticket_comments, ticket_history và backup_logs đạt chuẩn 3NF.")

    # SLIDE 8: LUỒNG XỬ LÝ & CHÍNH SÁCH SLA
    s8 = prs.slides.add_slide(blank)
    add_header_footer(s8, "3.4. Quy trình chuyển trạng thái & Chính sách SLA", "Tự động tính hạn cam kết xử lý theo mức độ ưu tiên", 8)
    add_picture_fit(s8, FIG_DIR / "fig_3_5_state_machine.png", 0.55, 1.25, 12.23, 5.55)
    add_notes(s8, "Luồng trạng thái đi từ Tiếp nhận -> Đang xử lý -> Hoàn thành -> Đã đóng, gắn chặt với 4 mức SLA 2h, 8h, 24h và 72h.")

    # SLIDE 9: GIAO DIỆN ĐĂNG NHẬP & DASHBOARD THỐNG KÊ
    s9 = prs.slides.add_slide(blank)
    add_header_footer(s9, "4.1. Giao diện thực tế — Dashboard Thống kê Tổng quan", "Chụp trực tiếp từ ứng dụng Angular 19 + Express.js đang vận hành", 9)
    add_picture_fit(s9, FIG_DIR / "ui_02_dashboard.png", 0.55, 1.22, 8.6, 5.65)
    add_card(s9, 9.35, 1.32, 3.45, 5.45, "Điểm nổi bật giao diện", [
        ("Màu sắc hài hòa: ", "Tông xanh TVU kết hợp nền sáng sạch và nhãn trạng thái trực quan."),
        ("4 thẻ KPI tức thì: ", "36 phiếu, 8 đang mở, 28 hoàn thành (77,8%), SLA đạt 100%."),
        ("Lọc theo thời gian: ", "Cập nhật biểu đồ theo loại, trạng thái, tháng và KTV."),
        ("Responsive SPA: ", "Tự thích nghi màn hình desktop và di động."),
    ], font_size=12.5)
    add_notes(s9, "Đây là ảnh chụp trực tiếp màn hình Dashboard của hệ thống với dữ liệu thực tế từ CSDL.")

    # SLIDE 10: GIAO DIỆN DANH SÁCH & CHI TIẾT XỬ LÝ
    s10 = prs.slides.add_slide(blank)
    add_header_footer(s10, "4.2. Giao diện Danh sách Yêu cầu & Chi tiết Điều phối", "Tìm kiếm lọc đa tiêu chí, xuất CSV, phân công KTV và nhật ký lịch sử", 10)
    add_picture_fit(s10, FIG_DIR / "ui_03_tickets.png", 0.55, 1.30, 5.95, 5.45)
    add_picture_fit(s10, FIG_DIR / "ui_04_ticket_detail.png", 6.80, 1.30, 5.95, 5.45)
    add_notes(s10, "Bên trái là màn hình danh sách tìm kiếm đa tiêu chí và xuất CSV; bên phải là chi tiết phiếu với Stepper 3 bước, bảng phân công KTV và lịch sử.")

    # SLIDE 11: KẾT QUẢ THỐNG KÊ THỰC NGHIỆM
    s11 = prs.slides.add_slide(blank)
    add_header_footer(s11, "4.3. Kết quả Thống kê Dữ liệu Thử nghiệm (N = 36 phiếu)", "Phân bố theo 4 danh mục chuẩn, trạng thái và xu hướng 6 tháng", 11)
    add_kpi_box(s11, 0.55, 1.24, 2.88, 1.32, "Tổng yêu cầu thử nghiệm", "36", "4 danh mục · 8 người dùng")
    add_kpi_box(s11, 3.67, 1.24, 2.88, 1.32, "Tỷ lệ hoàn thành", "77,8%", "28 / 36 phiếu đã giải quyết")
    add_kpi_box(s11, 6.79, 1.24, 2.88, 1.32, "Thời gian xử lý TB", "9,49 giờ", "Đo từ lúc tạo → hoàn thành")
    add_kpi_box(s11, 9.91, 1.24, 2.87, 1.32, "Tuân thủ cam kết SLA", "100%", "28 / 28 phiếu đúng hạn SLA")
    add_picture_fit(s11, FIG_DIR / "fig_4_1_category_status.png", 0.55, 2.72, 6.0, 4.18)
    add_picture_fit(s11, FIG_DIR / "fig_4_2_monthly_trend.png", 6.75, 2.72, 6.0, 4.18)
    add_notes(s11, "Số liệu thống kê cho thấy Phần mềm và Phần cứng chiếm tỷ trọng cao nhất (10 phiếu mỗi loại), thời gian xử lý trung bình đạt 9,49 giờ.")

    # SLIDE 12: SAO LƯU & PHỤC HỒI WEBSITE, CSDL
    s12 = prs.slides.add_slide(blank)
    add_header_footer(s12, "4.4. Giải pháp Sao lưu & Phục hồi Website, Cơ sở dữ liệu", "Bảo vệ 2 lớp: Giao diện Quản trị 1-click & Script PowerShell SHA-256", 12)
    add_picture_fit(s12, FIG_DIR / "ui_05_backup.png", 0.55, 1.25, 6.4, 5.55)
    add_picture_fit(s12, FIG_DIR / "fig_4_4_backup_restore_flow.png", 7.10, 1.25, 5.68, 3.0)
    add_card(s12, 7.10, 4.38, 5.68, 2.42, "Kết quả kiểm thử kịch bản sự cố", [
        ("Tạo sao lưu: ", "Xuất .sql (31,9 KB) + .json + website_source.zip (79,5 KB)."),
        ("Mô phỏng sự cố: ", "Xóa thử phiếu yêu cầu làm tổng giảm từ 37 xuống 36."),
        ("Phục hồi kiểm chứng: ", "Khớp 100% mã băm SHA-256, khôi phục đủ 37/37 phiếu."),
    ], bg_color=SOFT_TEAL, title_color=TEAL, font_size=12.0)
    add_notes(s12, "Trình bày trực quan màn hình Quản trị sao lưu & phục hồi cùng kết quả kiểm chứng thực tế khôi phục nguyên vẹn 100% dữ liệu.")

    # SLIDE 13: KẾT QUẢ KIỂM THỬ TÍCH HỢP TỰ ĐỘNG
    s13 = prs.slides.add_slide(blank)
    add_header_footer(s13, "4.5. Kết quả Kiểm thử Tự động Tích hợp (10 / 10 ĐẠT)", "Xác minh toàn bộ RESTful API, phân quyền RBAC và phục hồi dữ liệu", 13)
    add_table(s13, 0.55, 1.30, 12.23, 5.5,
              ["Mã ca", "Kịch bản kiểm thử tự động (scr/backend/src/tests/api.test.js)", "Thời gian", "Kết quả"],
              [
                  ["TC-01 / 02", "Healthcheck API, nạp dữ liệu mẫu & đăng nhập cấp JWT cho 3 vai trò", "327 ms", "ĐẠT"],
                  ["TC-03 / 04", "Lấy 4 danh mục chuẩn; gửi yêu cầu mới kèm tự sinh mã phiếu & hạn SLA", "32 ms", "ĐẠT"],
                  ["TC-05", "Kiểm thử RBAC: chặn người dùng thường phân công/sao lưu (HTTP 403)", "10 ms", "ĐẠT"],
                  ["TC-06 / 07", "Phân công KTV, đổi ưu tiên, chuyển trạng thái Tiếp nhận → Hoàn thành", "115 ms", "ĐẠT"],
                  ["TC-08", "Tìm kiếm lọc theo loại, trạng thái, ngày và xuất tệp báo cáo CSV", "16 ms", "ĐẠT"],
                  ["TC-09", "Kiểm chứng API thống kê tổng hợp đa chiều (/api/stats/overview)", "36 ms", "ĐẠT"],
                  ["TC-10", "Sao lưu → Xóa giả lập mất dữ liệu → Phục hồi toàn vẹn 100% bản ghi", "747 ms", "ĐẠT"],
              ], font_size=12.5)
    add_notes(s13, "Toàn bộ 10 ca kiểm thử tích hợp tự động đều vượt qua với tổng thời gian chạy dưới 1,3 giây.")

    # SLIDE 14: KẾT LUẬN & HƯỚNG PHÁT TRIỂN
    s14 = prs.slides.add_slide(blank)
    add_header_footer(s14, "5. Kết luận, Hạn chế & Hướng phát triển", "Tổng kết kết quả đạt được và định hướng mở rộng", 14)
    add_card(s14, 0.55, 1.32, 5.95, 5.4, "Kết quả đạt được", [
        ("Hoàn thành 100% yêu cầu Đề tài 1: ", "Đầy đủ nghiệp vụ tiếp nhận, phân loại 4 nhóm, ưu tiên SLA, phân công, trạng thái và thống kê."),
        ("Sản phẩm chạy thực tế & đóng gói tốt: ", "Angular 19 build không lỗi, Express API đạt 10/10 kiểm thử, sẵn sàng Docker Compose."),
        ("An toàn dữ liệu 2 lớp: ", "Sao lưu và phục hồi Website + CSDL có xác minh toàn vẹn SHA-256."),
        ("Hồ sơ đồ án chuẩn TVU: ", "Đầy đủ quyển báo cáo Word, Slide thuyết trình và cấu trúc GitHub Repository."),
    ], bg_color=SOFT_BLUE, title_color=NAVY)
    add_card(s14, 6.80, 1.32, 5.98, 5.4, "Hạn chế & Hướng phát triển", [
        ("Thông báo thời gian thực: ", "Bổ sung WebSocket (Socket.IO), Email SMTP và Bot Telegram/Zalo cảnh báo SLA."),
        ("Kho tri thức (Knowledge Base): ", "Cung cấp bài hướng dẫn tự khắc phục lỗi phổ biến trước khi gửi phiếu."),
        ("Tích hợp AI phân loại sự cố: ", "Gợi ý danh mục và mức ưu tiên tự động từ mô tả tiếng Việt."),
        ("Đăng nhập một lần (SSO/LDAP): ", "Kết nối tài khoản Microsoft 365 / Email chính thức của trường."),
    ], bg_color=LIGHT_BG, title_color=TEAL)
    add_notes(s14, "Tổng kết rõ những kết quả đạt được, nhìn nhận thẳng thắn hạn chế và đề xuất 4 hướng phát triển khả thi.")

    # SLIDE 15: CẢM ƠN & DEMO
    s15 = prs.slides.add_slide(blank)
    set_slide_bg(s15, NAVY)
    accent2 = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.18))
    accent2.fill.solid()
    accent2.fill.fore_color.rgb = TEAL
    accent2.line.fill.background()

    tb_th = s15.shapes.add_textbox(Inches(1.0), Inches(2.15), Inches(11.333), Inches(2.6))
    tf_th = tb_th.text_frame
    tf_th.word_wrap = True
    p1 = tf_th.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = "TRÂN TRỌNG CẢM ƠN QUÝ THẦY, CÔ!"
    r1.font.name = FONT_MAIN
    r1.font.size = Pt(34)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    p2 = tf_th.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(14)
    r2 = p2.add_run()
    r2.text = "Kính mong nhận được ý kiến góp ý và câu hỏi phản biện từ Hội đồng."
    r2.font.name = FONT_MAIN
    r2.font.size = Pt(18)
    r2.font.color.rgb = SOFT_BLUE

    p3 = tf_th.add_paragraph()
    p3.alignment = PP_ALIGN.CENTER
    p3.space_before = Pt(28)
    r3 = p3.add_run()
    r3.text = "Demo trực tiếp: http://localhost:3000  |  Docker: http://localhost:4200\nAdmin: admin@tvu.edu.vn / Admin@123  ·  KTV: ktv.minh@tvu.edu.vn / Tech@123"
    r3.font.name = FONT_MAIN
    r3.font.size = Pt(14)
    r3.font.color.rgb = SOFT_TEAL
    add_notes(s15, "Em xin kết thúc phần trình bày slide. Sau đây em xin phép chuyển sang phần demo trực tiếp ứng dụng và lắng nghe câu hỏi từ quý Thầy Cô.")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PATH))
    print(f"Đã tạo thành công bộ Slide thuyết trình ({TOTAL_SLIDES} slide) tại: {OUT_PATH}")
    return OUT_PATH


if __name__ == "__main__":
    build_presentation()
