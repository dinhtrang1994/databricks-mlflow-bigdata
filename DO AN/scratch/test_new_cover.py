import os
import sys
sys.stdout.reconfigure(encoding='utf-8')
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn

def build_test_cover():
    doc = docx.Document()
    
    # Lề chuẩn A4
    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(0.8)
    section.different_first_page_header_footer = True
    
    # Viền đôi trang bìa sang trọng chỉ áp dụng cho trang đầu tiên
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page" w:display="firstPage">\n'
        f'  <w:top w:val="double" w:sz="18" w:space="22" w:color="102C57"/>\n'
        f'  <w:left w:val="double" w:sz="18" w:space="22" w:color="102C57"/>\n'
        f'  <w:bottom w:val="double" w:sz="18" w:space="22" w:color="102C57"/>\n'
        f'  <w:right w:val="double" w:sz="18" w:space="22" w:color="102C57"/>\n'
        f'</w:pgBorders>'
    )
    section._sectPr.append(pgBorders)

    def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(
            f'<w:tcMar {nsdecls("w")}>\n'
            f'  <w:top w:w="{top}" w:type="dxa"/>\n'
            f'  <w:left w:w="{left}" w:type="dxa"/>\n'
            f'  <w:bottom w:w="{bottom}" w:type="dxa"/>\n'
            f'  <w:right w:w="{right}" w:type="dxa"/>\n'
            f'</w:tcMar>'
        )
        tcPr.append(tcMar)

    def set_cell_background(cell, color_hex):
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
        tcPr.append(shd)

    # 1. Cơ quan chủ quản / Trường học
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(4)
    p_inst.paragraph_format.space_after = Pt(2)
    p_inst.paragraph_format.line_spacing = 1.15
    
    r_inst1 = p_inst.add_run('TRƯỜNG ĐẠI HỌC QUẢN LÝ VÀ CÔNG NGHỆ TPHCM\n')
    r_inst1.font.name = 'Times New Roman'
    r_inst1.font.size = Pt(11.5)
    r_inst1.font.bold = True
    r_inst1.font.color.rgb = RGBColor(16, 44, 87) # Deep Navy
    
    r_inst2 = p_inst.add_run('KHÓA HỌC BIGDATA UFM_BD2')
    r_inst2.font.name = 'Times New Roman'
    r_inst2.font.size = Pt(10.5)
    r_inst2.font.bold = True
    r_inst2.font.color.rgb = RGBColor(90, 105, 120)

    # Đường phân cách nghệ thuật
    p_orn = doc.add_paragraph()
    p_orn.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_orn.paragraph_format.space_before = Pt(2)
    p_orn.paragraph_format.space_after = Pt(8)
    r_orn = p_orn.add_run('─── ❖ ───')
    r_orn.font.name = 'Times New Roman'
    r_orn.font.size = Pt(9.0)
    r_orn.font.color.rgb = RGBColor(148, 163, 184) # Muted Slate

    # 2. Tiêu đề báo cáo
    p_head = doc.add_paragraph()
    p_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_head.paragraph_format.space_before = Pt(2)
    p_head.paragraph_format.space_after = Pt(2)
    r_head = p_head.add_run('BÁO CÁO ĐỒ ÁN CUỐI KHÓA BIG DATA')
    r_head.font.name = 'Times New Roman'
    r_head.font.size = Pt(16.0)
    r_head.font.bold = True
    r_head.font.color.rgb = RGBColor(16, 44, 87)

    # Badge phụ đề chuyên đề
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(1)
    p_sub.paragraph_format.space_after = Pt(10)
    r_sub = p_sub.add_run('CHUYÊN ĐỀ: DỮ LIỆU LỚN TRÊN NỀN TẢNG DATABRICKS LAKEHOUSE')
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(9.5)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(37, 99, 235) # Blue Accent

    # 3. Khung Đề tài Nghiên cứu (Plaque Card)
    topic_table = doc.add_table(rows=1, cols=1)
    topic_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    topic_table.autofit = False
    topic_cell = topic_table.rows[0].cells[0]
    topic_cell.width = Inches(5.20)
    
    # XML cấu hình bảng đề tài
    tblPr_top = topic_table._tbl.tblPr
    tblPr_top.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr_top.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="7488" w:type="dxa"/>'))
    
    # Viền Card: Viền trái dày Crimson (#C0392B), các viền khác mảnh nhẹ (#CBD5E1)
    tcPr_top = topic_cell._tc.get_or_add_tcPr()
    tcBorders_top = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>\n'
        f'  <w:left w:val="single" w:sz="36" w:space="0" w:color="C0392B"/>\n'
        f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>\n'
        f'  <w:right w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>\n'
        f'</w:tcBorders>'
    )
    tcPr_top.append(tcBorders_top)
    set_cell_background(topic_cell, 'F8FAFC')
    set_cell_margins(topic_cell, top=100, bottom=110, left=150, right=150)
    
    p_t_lbl = topic_cell.paragraphs[0]
    p_t_lbl.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t_lbl.paragraph_format.space_before = Pt(0)
    p_t_lbl.paragraph_format.space_after = Pt(3)
    r_tl = p_t_lbl.add_run('ĐỀ TÀI:')
    r_tl.font.name = 'Times New Roman'
    r_tl.font.size = Pt(11.0)
    r_tl.font.bold = True
    r_tl.font.color.rgb = RGBColor(192, 57, 43) # Crimson Red

    p_t_name = topic_cell.add_paragraph()
    p_t_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t_name.paragraph_format.space_before = Pt(0)
    p_t_name.paragraph_format.space_after = Pt(0)
    p_t_name.paragraph_format.line_spacing = 1.25
    
    r_tn1 = p_t_name.add_run('DỰ ĐOÁN RỦI RO GIAO HÀNG TRỄ\n')
    r_tn1.font.name = 'Times New Roman'
    r_tn1.font.size = Pt(13.0)
    r_tn1.font.bold = True
    r_tn1.font.color.rgb = RGBColor(16, 44, 87)
    
    r_tn2 = p_t_name.add_run('TRONG CHUỖI CUNG ỨNG THIẾT BỊ ĐIỆN TỬ TOÀN CẦU\n')
    r_tn2.font.name = 'Times New Roman'
    r_tn2.font.size = Pt(13.0)
    r_tn2.font.bold = True
    r_tn2.font.color.rgb = RGBColor(16, 44, 87)

    r_tn3 = p_t_name.add_run('CỦA SAMSUNG ELECTRONICS')
    r_tn3.font.name = 'Times New Roman'
    r_tn3.font.size = Pt(13.0)
    r_tn3.font.bold = True
    r_tn3.font.color.rgb = RGBColor(16, 44, 87)

    # Khoảng cách trước bảng
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(4)
    p_sp.paragraph_format.space_after = Pt(0)
    p_sp.paragraph_format.line_spacing = 0.5

    # 4. Bảng thông tin sinh viên & đề tài (2 cột, chuẩn Quy tắc 3.2: 1.85" và 3.35")
    meta_table = doc.add_table(rows=0, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    meta_items = [
        ('Giảng viên hướng dẫn:', 'Trần Mạnh Tường', RGBColor(192, 57, 43)),
        ('Người thực hiện đề tài:', 'Đinh Nguyễn Huyền Trang', RGBColor(16, 44, 87)),
        ('Mã số sinh viên (MSSV):', '2403700115', None),
        ('Trường đại học:', 'Trường Đại học Quản lý và Công nghệ TPHCM', None),
        ('Tên môn học:', 'Dữ Liệu Lớn (BigData)', None),
        ('Khóa học đào tạo:', 'BigData UFM_BD2 (Samsung Innovation Campus - SIC)', None),
        ('Nền tảng thực thi:', 'Databricks Lakehouse Platform\n(Databricks Community Cloud)', None),
        ('Kiến trúc luồng dữ liệu:', 'Medallion Lakehouse Architecture\n(Bronze - Silver - Gold Delta Tables)', None),
        ('Quy mô tập dữ liệu:', '500.000 dòng dữ liệu đơn hàng chuỗi cung ứng toàn cầu, 22 trường thuộc tính (133.5 MB)', None),
        ('Link Dashboard Online:', 'https://myth-adjacent-polar-gratuit.trycloudflare.com', RGBColor(0, 102, 204))
    ]

    for row_idx, (label, val, c_rgb) in enumerate(meta_items):
        row_obj = meta_table.add_row()
        trPr = row_obj._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        row_c = row_obj.cells
        
        # Zebra shading nhẹ
        row_bg = 'F8FAFC' if row_idx % 2 == 1 else 'FFFFFF'
        set_cell_background(row_c[0], row_bg)
        set_cell_background(row_c[1], row_bg)
        
        p0 = row_c[0].paragraphs[0]
        p0.paragraph_format.line_spacing = 1.12
        p0.paragraph_format.space_after = Pt(1.5)
        p0.paragraph_format.keep_together = True
        r0 = p0.add_run(f'• {label}')
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(9.8)
        r0.font.bold = True
        r0.font.color.rgb = RGBColor(51, 65, 85) # Slate 700
        
        p1 = row_c[1].paragraphs[0]
        p1.paragraph_format.line_spacing = 1.12
        p1.paragraph_format.space_after = Pt(1.5)
        p1.paragraph_format.keep_together = True
        r1 = p1.add_run(val)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(9.8)
        r1.font.bold = True
        if c_rgb:
            r1.font.color.rgb = c_rgb
        else:
            r1.font.color.rgb = RGBColor(15, 23, 42)

        if row_idx < len(meta_items) - 1:
            p0.paragraph_format.keep_with_next = True
            p1.paragraph_format.keep_with_next = True

        set_cell_margins(row_c[0], top=25, bottom=25, left=35, right=35)
        set_cell_margins(row_c[1], top=25, bottom=25, left=35, right=35)
        row_c[0].width = Inches(1.85)
        row_c[1].width = Inches(3.35)
        for old_tcw in row_c[0]._tc.get_or_add_tcPr().findall(qn('w:tcW')):
            row_c[0]._tc.get_or_add_tcPr().remove(old_tcw)
        for old_tcw in row_c[1]._tc.get_or_add_tcPr().findall(qn('w:tcW')):
            row_c[1]._tc.get_or_add_tcPr().remove(old_tcw)
        row_c[0]._tc.get_or_add_tcPr().append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="2664" w:type="dxa"/>'))
        row_c[1]._tc.get_or_add_tcPr().append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="4824" w:type="dxa"/>'))

        # Viền hàng: Viền trên nếu row 0, viền dưới nếu row cuối, hoặc viền chấm phân cách
        border_top_xml = 'w:val="single" w:sz="10" w:space="0" w:color="102C57"' if row_idx == 0 else 'w:val="none"'
        border_bot_xml = 'w:val="single" w:sz="10" w:space="0" w:color="102C57"' if row_idx == len(meta_items) - 1 else 'w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"'
        
        tcBorders_c0 = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>\n'
            f'  <w:top {border_top_xml}/>\n'
            f'  <w:left w:val="none"/>\n'
            f'  <w:bottom {border_bot_xml}/>\n'
            f'  <w:right w:val="none"/>\n'
            f'</w:tcBorders>'
        )
        tcBorders_c1 = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>\n'
            f'  <w:top {border_top_xml}/>\n'
            f'  <w:left w:val="none"/>\n'
            f'  <w:bottom {border_bot_xml}/>\n'
            f'  <w:right w:val="none"/>\n'
            f'</w:tcBorders>'
        )
        row_c[0]._tc.get_or_add_tcPr().append(tcBorders_c0)
        row_c[1]._tc.get_or_add_tcPr().append(tcBorders_c1)

    meta_table.columns[0].width = Inches(1.85)
    meta_table.columns[1].width = Inches(3.35)
    tblPr_meta = meta_table._tbl.tblPr
    for old_w in tblPr_meta.findall(qn('w:tblW')):
        tblPr_meta.remove(old_w)
    for old_l in tblPr_meta.findall(qn('w:tblLayout')):
        tblPr_meta.remove(old_l)
    tblPr_meta.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr_meta.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="7488" w:type="dxa"/>'))

    # 5. Khung Tuyên bố miễn trừ trách nhiệm học thuật (Disclaimer Box dạng Callout)
    disc_table = doc.add_table(rows=1, cols=1)
    disc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    disc_table.autofit = False
    disc_cell = disc_table.rows[0].cells[0]
    disc_cell.width = Inches(5.20)
    
    tblPr_disc = disc_table._tbl.tblPr
    tblPr_disc.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr_disc.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="7488" w:type="dxa"/>'))
    
    tcPr_disc = disc_cell._tc.get_or_add_tcPr()
    tcBorders_disc = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="none"/>\n'
        f'  <w:left w:val="single" w:sz="20" w:space="0" w:color="64748B"/>\n'
        f'  <w:bottom w:val="none"/>\n'
        f'  <w:right w:val="none"/>\n'
        f'</w:tcBorders>'
    )
    tcPr_disc.append(tcBorders_disc)
    set_cell_background(disc_cell, 'F1F5F9')
    set_cell_margins(disc_cell, top=50, bottom=50, left=80, right=60)

    p_disc_t = disc_cell.paragraphs[0]
    p_disc_t.paragraph_format.space_before = Pt(0)
    p_disc_t.paragraph_format.space_after = Pt(1.5)
    p_disc_t.paragraph_format.line_spacing = 1.1
    r_disc_title = p_disc_t.add_run('⚖️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM HỌC THUẬT (ACADEMIC DISCLAIMER):')
    r_disc_title.font.name = 'Times New Roman'
    r_disc_title.font.size = Pt(8.5)
    r_disc_title.font.bold = True
    r_disc_title.font.color.rgb = RGBColor(71, 85, 105)

    p_disc_b = disc_cell.add_paragraph()
    p_disc_b.paragraph_format.space_before = Pt(0)
    p_disc_b.paragraph_format.space_after = Pt(0)
    p_disc_b.paragraph_format.line_spacing = 1.15
    r_disc_body = p_disc_b.add_run(
        'Hệ thống mô phỏng và đề tài nghiên cứu này được thực hiện hoàn toàn vì mục đích học thuật '
        'trong khuôn khổ môn học Dữ Liệu Lớn (BigData). Toàn bộ số liệu và kịch bản vận hành được '
        'tạo dựng theo phương pháp mô phỏng học thuật chuẩn hóa (Synthetic Benchmark) dựa trên chuẩn '
        'chuỗi cung ứng quốc tế DataCo, không sử dụng dữ liệu bảo mật nội bộ và KHÔNG đại diện cho '
        'phát ngôn chính thức của Tập đoàn Samsung Electronics.'
    )
    r_disc_body.font.name = 'Times New Roman'
    r_disc_body.font.size = Pt(8.0)
    r_disc_body.font.italic = True
    r_disc_body.font.color.rgb = RGBColor(100, 116, 139)

    # 6. Địa điểm & Năm thực hiện (City & Year)
    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_foot.paragraph_format.space_before = Pt(8)
    p_foot.paragraph_format.space_after = Pt(0)
    r_foot = p_foot.add_run('TP. HỒ CHÍ MINH, THÁNG 10/2026')
    r_foot.font.name = 'Times New Roman'
    r_foot.font.size = Pt(10.0)
    r_foot.font.bold = True
    r_foot.font.color.rgb = RGBColor(71, 85, 105)

    doc.add_page_break()

    # Trang 2 giả lập để test ngắt trang
    p2 = doc.add_paragraph()
    p2.add_run('LỜI CẢM ƠN (TRANG 2)')
    
    doc.save('scratch/test_cover_page.docx')
    print('Generated scratch/test_cover_page.docx')

build_test_cover()
