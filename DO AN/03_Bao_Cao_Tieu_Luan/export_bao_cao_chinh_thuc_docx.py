import os
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
import html
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_official_document():
    doc = docx.Document()
    
    # Thiết lập lề trang chuẩn đồ án tốt nghiệp A4
    for section in doc.sections:
        section.top_margin = Inches(0.8)      # 2.0 cm
        section.bottom_margin = Inches(0.8)   # 2.0 cm
        section.left_margin = Inches(1.0)     # 2.5 cm (đóng gáy)
        section.right_margin = Inches(0.8)    # 2.0 cm
        
        # Đánh dấu số trang ở góc dưới bên phải (trừ trang bìa)
        section.different_first_page_header_footer = True
        
        # Viền đôi trang bìa sang trọng chỉ áp dụng riêng cho trang đầu tiên (Academic Royal Double Border)
        pgBorders = parse_xml(
            f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page" w:display="firstPage">\n'
            f'  <w:top w:val="double" w:sz="18" w:space="22" w:color="102C57"/>\n'
            f'  <w:left w:val="double" w:sz="18" w:space="22" w:color="102C57"/>\n'
            f'  <w:bottom w:val="double" w:sz="18" w:space="22" w:color="102C57"/>\n'
            f'  <w:right w:val="double" w:sz="18" w:space="22" w:color="102C57"/>\n'
            f'</w:pgBorders>'
        )
        section._sectPr.append(pgBorders)
        
        footer = section.footer
        p_ft = footer.paragraphs[0]
        p_ft.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_ft.paragraph_format.line_spacing = 1.0
        p_ft.paragraph_format.space_before = Pt(4)
        p_ft.paragraph_format.space_after = Pt(0)
        
        r_txt = p_ft.add_run('Trang ')
        r_txt.font.name = 'Times New Roman'
        r_txt.font.size = Pt(9.5)
        r_txt.font.italic = True
        r_txt.font.color.rgb = RGBColor(120, 120, 120)
        
        fld_p = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
        p_ft._p.append(fld_p)
        
        r_slash = p_ft.add_run(' / ')
        r_slash.font.name = 'Times New Roman'
        r_slash.font.size = Pt(9.5)
        r_slash.font.italic = True
        r_slash.font.color.rgb = RGBColor(120, 120, 120)
        
        fld_np = parse_xml(r'<w:fldSimple %s w:instr="NUMPAGES"/>' % nsdecls('w'))
        p_ft._p.append(fld_np)

    # Tự động cập nhật toàn bộ cây mục lục và các trường số trang khi mở file Word (Auto-update TOC on Open)
    doc.settings.element.append(parse_xml(f'<w:updateFields {nsdecls("w")} w:val="true"/>'))

    # Style Normal mặc định
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(11.5)
    normal_style.font.color.rgb = RGBColor(30, 30, 30)
    normal_style.paragraph_format.line_spacing = 1.2
    normal_style.paragraph_format.space_after = Pt(4)
    normal_style.paragraph_format.keep_together = True
    normal_style.paragraph_format.widow_control = True

    # Tự động gắn <w:keepLines/> cho toàn bộ đoạn văn bản trong tài liệu để không bao giờ bị ngắt đôi qua 2 trang
    orig_add_paragraph = doc.add_paragraph
    def add_para_keep_together(*args, **kwargs):
        p = orig_add_paragraph(*args, **kwargs)
        p.paragraph_format.keep_together = True
        pPr = p._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
        return p
    doc.add_paragraph = add_para_keep_together

    # Quản lý Bookmark ID duy nhất
    bookmark_counter = 0

    def add_bookmark(p, bm_name):
        nonlocal bookmark_counter
        bookmark_counter += 1
        bm_id = str(bookmark_counter)
        bm_start = parse_xml(f'<w:bookmarkStart {nsdecls("w")} w:id="{bm_id}" w:name="{bm_name}"/>')
        bm_end = parse_xml(f'<w:bookmarkEnd {nsdecls("w")} w:id="{bm_id}"/>')
        p._p.insert(0, bm_start)
        p._p.append(bm_end)

    # Helper thêm tiêu đề chương
    def add_chapter_title(text, bm_name=None):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(6)
        h.paragraph_format.keep_with_next = True
        pPr = h._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:outlineLvl {nsdecls("w")} w:val="0"/>'))
        pPr.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))
        if bm_name:
            add_bookmark(h, bm_name)
        r = h.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(16, 44, 87) # Navy
        return h

    # Helper thêm mục con cấp 2
    def add_section_h2(text, bm_name=None):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(9)
        h.paragraph_format.space_after = Pt(3)
        h.paragraph_format.keep_with_next = True
        pPr = h._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:outlineLvl {nsdecls("w")} w:val="1"/>'))
        pPr.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))
        if bm_name:
            add_bookmark(h, bm_name)
        r = h.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(24, 43, 73)
        return h

    # Helper thêm mục con cấp 3
    def add_section_h3(text, bm_name=None):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(6)
        h.paragraph_format.space_after = Pt(2)
        h.paragraph_format.keep_with_next = True
        pPr = h._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:outlineLvl {nsdecls("w")} w:val="2"/>'))
        pPr.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))
        if bm_name:
            add_bookmark(h, bm_name)
        r = h.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.italic = True
        r.font.color.rgb = RGBColor(40, 60, 90)
        return h

    # Helper thêm bullet point: Đề mục chữ đậm ở dòng trên, phần giải thích chữ thường XUỐNG DÒNG
    def add_bullet(bold_prefix, text):
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(1.5)
        bp.paragraph_format.space_after = Pt(2.5)
        bp.paragraph_format.line_spacing = 1.15
        pPr = bp._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
        prefix_clean = bold_prefix.rstrip(': ') + ':'
        r_b = bp.add_run(prefix_clean)
        r_b.font.name = 'Times New Roman'
        r_b.bold = True
        bp.add_run('\n')  # Xuống dòng sau đề mục chữ đậm theo chỉ đạo người dùng
        r_t = bp.add_run(text)
        r_t.font.name = 'Times New Roman'
        return bp

    # Helper thêm khối tiêu đề gạch đầu dòng + đoạn diễn giải xuống dòng
    def add_bullet_multiline(title_text, body_text):
        p_t = doc.add_paragraph()
        p_t.paragraph_format.space_before = Pt(3)
        p_t.paragraph_format.space_after = Pt(1)
        p_t.paragraph_format.line_spacing = 1.15
        p_t.paragraph_format.keep_with_next = True
        pPr_t = p_t._p.get_or_add_pPr()
        pPr_t.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
        pPr_t.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))
        r_t = p_t.add_run(title_text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11.0)
        r_t.font.bold = True
        r_t.font.color.rgb = RGBColor(24, 43, 73)

        p_b = doc.add_paragraph()
        p_b.paragraph_format.left_indent = Inches(0.25)
        p_b.paragraph_format.space_before = Pt(0)
        p_b.paragraph_format.space_after = Pt(3)
        p_b.paragraph_format.line_spacing = 1.15
        pPr_b = p_b._p.get_or_add_pPr()
        pPr_b.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
        r_b = p_b.add_run(body_text)
        r_b.font.name = 'Times New Roman'
        r_b.font.size = Pt(10.5)
        return p_b

    # Helper thêm mục trong cây mục lục có gắn link Hyperlink để click nhảy trực tiếp tới đề mục
    def add_toc_item_linked(title, pg, lvl, bm_name):
        p_toc = doc.add_paragraph()
        p_toc.paragraph_format.line_spacing = 1.15
        p_toc.paragraph_format.space_before = Pt(1.5)
        p_toc.paragraph_format.space_after = Pt(1.5)
        if lvl == 2:
            p_toc.paragraph_format.left_indent = Inches(0.25)
        elif lvl == 3:
            p_toc.paragraph_format.left_indent = Inches(0.45)
            
        pPr_toc = p_toc._p.get_or_add_pPr()
        pPr_toc.append(parse_xml(
            f'<w:tabs {nsdecls("w")}>\n'
            f'  <w:tab {nsdecls("w")} w:val="right" w:leader="dot" w:pos="9072"/>\n'
            f'</w:tabs>'
        ))

        b_val = "1" if lvl == 1 else "0"
        sz_val = "20" if lvl == 1 else "19"
        color_val = "102C57" if lvl == 1 else "282828"
        pg_color = "102C57" if lvl == 1 else "505050"
        esc_title = html.escape(title)

        hl_xml = (
            f'<w:hyperlink {nsdecls("w")} w:anchor="{bm_name}" w:history="1">\n'
            f'  <w:r>\n'
            f'    <w:rPr>\n'
            f'      <w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>\n'
            f'      <w:sz {nsdecls("w")} w:val="{sz_val}"/>\n'
            f'      <w:b {nsdecls("w")} w:val="{b_val}"/>\n'
            f'      <w:color {nsdecls("w")} w:val="{color_val}"/>\n'
            f'    </w:rPr>\n'
            f'    <w:t {nsdecls("w")}>{esc_title}</w:t>\n'
            f'  </w:r>\n'
            f'  <w:r>\n'
            f'    <w:tab {nsdecls("w")}/>\n'
            f'  </w:r>\n'
            f'  <w:r>\n'
            f'    <w:rPr>\n'
            f'      <w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>\n'
            f'      <w:sz {nsdecls("w")} w:val="19"/>\n'
            f'      <w:b {nsdecls("w")} w:val="{b_val}"/>\n'
            f'      <w:color {nsdecls("w")} w:val="{pg_color}"/>\n'
            f'    </w:rPr>\n'
            f'    <w:t {nsdecls("w")}>{pg}</w:t>\n'
            f'  </w:r>\n'
            f'</w:hyperlink>'
        )
        p_toc._p.append(parse_xml(hl_xml))
        return p_toc

    # Helper thêm mục trong danh mục bảng biểu & hình ảnh có link Hyperlink
    def add_list_item_linked(title, pg, bm_name):
        p_item = doc.add_paragraph()
        p_item.paragraph_format.line_spacing = 1.15
        p_item.paragraph_format.space_before = Pt(2.0)
        p_item.paragraph_format.space_after = Pt(2.0)
        pPr = p_item._p.get_or_add_pPr()
        pPr.append(parse_xml(
            f'<w:tabs {nsdecls("w")}>\n'
            f'  <w:tab {nsdecls("w")} w:val="right" w:leader="dot" w:pos="9072"/>\n'
            f'</w:tabs>'
        ))
        esc_title = html.escape(title)
        hl_xml = (
            f'<w:hyperlink {nsdecls("w")} w:anchor="{bm_name}" w:history="1">\n'
            f'  <w:r>\n'
            f'    <w:rPr>\n'
            f'      <w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>\n'
            f'      <w:sz {nsdecls("w")} w:val="19"/>\n'
            f'      <w:color {nsdecls("w")} w:val="282828"/>\n'
            f'    </w:rPr>\n'
            f'    <w:t {nsdecls("w")}>{esc_title}</w:t>\n'
            f'  </w:r>\n'
            f'  <w:r>\n'
            f'    <w:tab {nsdecls("w")}/>\n'
            f'  </w:r>\n'
            f'  <w:r>\n'
            f'    <w:rPr>\n'
            f'      <w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>\n'
            f'      <w:sz {nsdecls("w")} w:val="19"/>\n'
            f'      <w:b {nsdecls("w")} w:val="1"/>\n'
            f'      <w:color {nsdecls("w")} w:val="102C57"/>\n'
            f'    </w:rPr>\n'
            f'    <w:t {nsdecls("w")}>{pg}</w:t>\n'
            f'  </w:r>\n'
            f'</w:hyperlink>'
        )
        p_item._p.append(parse_xml(hl_xml))
        return p_item

    # Helper thêm code block
    def add_code_block(code_text):
        p_code = doc.add_paragraph()
        p_code.paragraph_format.line_spacing = 1.1
        p_code.paragraph_format.space_before = Pt(3)
        p_code.paragraph_format.space_after = Pt(5)
        pPr = p_code._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
        r_c = p_code.add_run(code_text)
        r_c.font.name = 'Consolas'
        r_c.font.size = Pt(8.5)
        r_c.font.color.rgb = RGBColor(16, 44, 87)
        return p_code

    # Helper chèn hình ảnh nguyên khối chống chồng hình, chống đè chữ
    def add_image_with_caption(img_path, caption_text, width_inches=5.2, bm_name=None):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        workspace_dir = os.path.dirname(script_dir)
        
        candidates = [
            img_path,
            os.path.join(script_dir, img_path),
            os.path.join(script_dir, 'images', os.path.basename(img_path)),
            os.path.join(workspace_dir, img_path),
            os.path.join(workspace_dir, '03_Bao_Cao_Tieu_Luan', 'images', os.path.basename(img_path)),
            os.path.join(workspace_dir, '04_Tai_Lieu_QMD', 'images', os.path.basename(img_path))
        ]
        
        resolved_path = None
        for cand in candidates:
            if cand and os.path.exists(cand):
                resolved_path = cand
                break
                
        if resolved_path:
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.line_spacing = 1.0       # Giữ line-spacing = 1.0 tuyệt đối tránh đè hình
            p_img.paragraph_format.space_before = Pt(6)
            p_img.paragraph_format.space_after = Pt(2)
            p_img.paragraph_format.keep_with_next = True    # Giữ hình và chú thích luôn cùng trang
            pPr_img = p_img._p.get_or_add_pPr()
            pPr_img.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
            pPr_img.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))

            r_img = p_img.add_run()
            r_img.add_picture(resolved_path, width=Inches(width_inches))
            
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.line_spacing = 1.1
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(6)
            pPr_cap = p_cap._p.get_or_add_pPr()
            pPr_cap.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
            if bm_name:
                add_bookmark(p_cap, bm_name)

            r_cap = p_cap.add_run(caption_text)
            r_cap.font.name = 'Times New Roman'
            r_cap.font.size = Pt(9.5)
            r_cap.font.italic = True
            r_cap.font.color.rgb = RGBColor(80, 80, 80)
            print(f"[OK Image] Đã chèn hình: {caption_text}")
        else:
            print(f"[WARN Image] Không tìm thấy ảnh cho: {caption_text} (path: {img_path})")

    # Helper format bảng chuẩn học thuật APA 7th
    def format_academic_table(table, col_widths, col_alignments, keep_with_next_paragraph=False):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        tblPr = table._tbl.tblPr
        for old_w in tblPr.findall(qn('w:tblW')):
            tblPr.remove(old_w)
        for old_l in tblPr.findall(qn('w:tblLayout')):
            tblPr.remove(old_l)
        tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
        total_dxa = sum(int(round(w * 1440)) for w in col_widths)
        tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="{total_dxa}" w:type="dxa"/>'))
        
        for col_idx, w in enumerate(col_widths):
            if col_idx < len(table.columns):
                table.columns[col_idx].width = Inches(w)
                
        num_rows = len(table.rows)
        for row_idx, row in enumerate(table.rows):
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
            if row_idx == 0:
                trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
                
            for col_idx, cell in enumerate(row.cells):
                cell.width = Inches(col_widths[col_idx])
                tcPr = cell._tc.get_or_add_tcPr()
                for old_tcw in tcPr.findall(qn('w:tcW')):
                    tcPr.remove(old_tcw)
                dxa_val = int(round(col_widths[col_idx] * 1440))
                tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{dxa_val}" w:type="dxa"/>'))
                
                # Khóa keep_with_next từ dòng 0 đến N-2 để giữ bảng luôn trọn vẹn trên 1 trang
                if row_idx < num_rows - 1:
                    for p_cell in cell.paragraphs:
                        p_cell.paragraph_format.keep_with_next = True
                elif keep_with_next_paragraph:
                    for p_cell in cell.paragraphs:
                        p_cell.paragraph_format.keep_with_next = True
                
                if row_idx == 0:
                    set_cell_margins(cell, top=80, bottom=80, left=90, right=90)
                else:
                    set_cell_margins(cell, top=45, bottom=45, left=90, right=90)
                    
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                for p in cell.paragraphs:
                    p.alignment = col_alignments[col_idx]
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.15
                    for r in p.runs:
                        r.font.name = 'Times New Roman'
                        if row_idx == 0:
                            r.font.size = Pt(9.5)
                            r.font.bold = True
                            r.font.color.rgb = RGBColor(255, 255, 255)
                        else:
                            r.font.size = Pt(9.5)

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

    # ==========================
    # TRANG BÌA CHÍNH (COVER PAGE) - THIẾT KẾ ĐẲNG CẤP HỌC THUẬT CHUẨN MỰC
    # ==========================
    # 1. Cơ quan chủ quản / Đơn vị đào tạo
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(8)
    p_inst.paragraph_format.space_after = Pt(2)
    p_inst.paragraph_format.line_spacing = 1.15
    
    r_inst1 = p_inst.add_run('TRƯỜNG ĐẠI HỌC QUẢN LÝ VÀ CÔNG NGHỆ TPHCM\n')
    r_inst1.font.name = 'Times New Roman'
    r_inst1.font.size = Pt(11.5)
    r_inst1.font.bold = True
    r_inst1.font.color.rgb = RGBColor(16, 44, 87) # Deep Navy
    
    r_inst2 = p_inst.add_run('KHÓA ĐÀO TẠO DỮ LIỆU LỚN (BIGDATA) • LỚP UFM_BD2')
    r_inst2.font.name = 'Times New Roman'
    r_inst2.font.size = Pt(10.5)
    r_inst2.font.bold = True
    r_inst2.font.color.rgb = RGBColor(71, 85, 105) # Slate

    # Đường phân cách nghệ thuật thanh nhã
    p_orn = doc.add_paragraph()
    p_orn.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_orn.paragraph_format.space_before = Pt(3)
    p_orn.paragraph_format.space_after = Pt(10)
    r_orn = p_orn.add_run('─── ❖ ───')
    r_orn.font.name = 'Times New Roman'
    r_orn.font.size = Pt(9.5)
    r_orn.font.color.rgb = RGBColor(148, 163, 184) # Muted Slate

    # 2. Tiêu đề báo cáo đồ án
    p_head = doc.add_paragraph()
    p_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_head.paragraph_format.space_before = Pt(4)
    p_head.paragraph_format.space_after = Pt(3)
    r_head = p_head.add_run('BÁO CÁO ĐỒ ÁN CUỐI KHÓA BIG DATA')
    r_head.font.name = 'Times New Roman'
    r_head.font.size = Pt(16.5)
    r_head.font.bold = True
    r_head.font.color.rgb = RGBColor(16, 44, 87)

    # Phụ đề định danh chuyên đề học phần
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(2)
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run('CHUYÊN ĐỀ: DỮ LIỆU LỚN TRÊN NỀN TẢNG DATABRICKS LAKEHOUSE')
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(10.0)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(30, 64, 175) # Blue Accent

    # 3. Khung Đề tài Nghiên cứu Danh giá (Executive Topic Showcase Box)
    topic_table = doc.add_table(rows=1, cols=1)
    topic_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    topic_table.autofit = False
    topic_cell = topic_table.rows[0].cells[0]
    topic_cell.width = Inches(5.65)
    
    tblPr_top = topic_table._tbl.tblPr
    for old_w in tblPr_top.findall(qn('w:tblW')):
        tblPr_top.remove(old_w)
    for old_l in tblPr_top.findall(qn('w:tblLayout')):
        tblPr_top.remove(old_l)
    tblPr_top.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr_top.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="8136" w:type="dxa"/>'))
    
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
    set_cell_margins(topic_cell, top=100, bottom=110, left=70, right=70)
    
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
    r_tn1.font.size = Pt(11.5)
    r_tn1.font.bold = True
    r_tn1.font.color.rgb = RGBColor(16, 44, 87)
    
    r_tn2 = p_t_name.add_run('TRONG CHUỖI CUNG ỨNG THIẾT BỊ ĐIỆN TỬ TOÀN CẦU\n')
    r_tn2.font.name = 'Times New Roman'
    r_tn2.font.size = Pt(11.5)
    r_tn2.font.bold = True
    r_tn2.font.color.rgb = RGBColor(16, 44, 87)

    r_tn3 = p_t_name.add_run('CỦA SAMSUNG ELECTRONICS')
    r_tn3.font.name = 'Times New Roman'
    r_tn3.font.size = Pt(11.5)
    r_tn3.font.bold = True
    r_tn3.font.color.rgb = RGBColor(16, 44, 87)

    # Đệm khoảng cách trước bảng
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(6)
    p_sp.paragraph_format.space_after = Pt(0)
    p_sp.paragraph_format.line_spacing = 0.5

    # 4. Bảng thông tin sinh viên & đề tài (2 cột - Chuẩn Quy tắc 3.2: 1.85" và 3.35", tổng 5.20")
    meta_table = doc.add_table(rows=0, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    meta_items = [
        ('Giảng viên hướng dẫn:', 'Trần Mạnh Tường', RGBColor(192, 57, 43)),
        ('Sinh viên thực hiện:', 'Đinh Nguyễn Huyền Trang', RGBColor(16, 44, 87)),
        ('Mã số sinh viên (MSSV):', '2403700115', None),
        ('Trường đại học:', 'Trường Đại học Quản lý và Công nghệ TPHCM', None),
        ('Khóa đào tạo:', 'BigData UFM_BD2 (Samsung Innovation Campus - SIC)', None),
        ('Nền tảng thực thi:', 'Databricks Lakehouse Platform\n(Databricks Community Cloud)', None),
        ('Kiến trúc luồng dữ liệu:', 'Medallion Lakehouse Architecture\n(Bronze - Silver - Gold Delta Tables)', None),
        ('Quy mô dữ liệu nghiên cứu:', '500.000 dòng dữ liệu đơn hàng chuỗi cung ứng toàn cầu, 22 trường thuộc tính (133.5 MB)', None),
        ('Dashboard trực tuyến:', 'https://deal-college-themes-newly.trycloudflare.com', RGBColor(0, 102, 204))
    ]

    for row_idx, (label, val, c_rgb) in enumerate(meta_items):
        row_obj = meta_table.add_row()
        trPr = row_obj._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        row_c = row_obj.cells
        
        # Zebra shading nhẹ nhàng tạo chiều sâu thẩm mỹ
        row_bg = 'F8FAFC' if row_idx % 2 == 1 else 'FFFFFF'
        set_cell_background(row_c[0], row_bg)
        set_cell_background(row_c[1], row_bg)
        
        p0 = row_c[0].paragraphs[0]
        p0.paragraph_format.line_spacing = 1.15
        p0.paragraph_format.space_after = Pt(2.0)
        p0.paragraph_format.keep_together = True
        r0 = p0.add_run(f'• {label}')
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(10.0)
        r0.font.bold = True
        r0.font.color.rgb = RGBColor(51, 65, 85) # Slate 700
        
        p1 = row_c[1].paragraphs[0]
        p1.paragraph_format.line_spacing = 1.15
        p1.paragraph_format.space_after = Pt(2.0)
        p1.paragraph_format.keep_together = True
        r1 = p1.add_run(val)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(10.0)
        r1.font.bold = True
        if c_rgb:
            r1.font.color.rgb = c_rgb
        else:
            r1.font.color.rgb = RGBColor(15, 23, 42)

        if row_idx < len(meta_items) - 1:
            p0.paragraph_format.keep_with_next = True
            p1.paragraph_format.keep_with_next = True

        set_cell_margins(row_c[0], top=30, bottom=30, left=40, right=40)
        set_cell_margins(row_c[1], top=30, bottom=30, left=40, right=40)
        row_c[0].width = Inches(1.85)
        row_c[1].width = Inches(3.35)
        for old_tcw in row_c[0]._tc.get_or_add_tcPr().findall(qn('w:tcW')):
            row_c[0]._tc.get_or_add_tcPr().remove(old_tcw)
        for old_tcw in row_c[1]._tc.get_or_add_tcPr().findall(qn('w:tcW')):
            row_c[1]._tc.get_or_add_tcPr().remove(old_tcw)
        row_c[0]._tc.get_or_add_tcPr().append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="2664" w:type="dxa"/>'))
        row_c[1]._tc.get_or_add_tcPr().append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="4824" w:type="dxa"/>'))

        # Viền bảng tinh tế: Viền trên nếu row 0, viền dưới nếu row cuối, viền ngang mảnh ở giữa
        border_top_xml = 'w:val="single" w:sz="12" w:space="0" w:color="102C57"' if row_idx == 0 else 'w:val="none"'
        border_bot_xml = 'w:val="single" w:sz="12" w:space="0" w:color="102C57"' if row_idx == len(meta_items) - 1 else 'w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"'
        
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

    # 5. Địa điểm & Thời gian thực hiện chuẩn học thuật Việt Nam
    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_foot.paragraph_format.space_before = Pt(24)
    p_foot.paragraph_format.space_after = Pt(0)
    r_foot = p_foot.add_run('TP. HỒ CHÍ MINH, THÁNG 10/2026')
    r_foot.font.name = 'Times New Roman'
    r_foot.font.size = Pt(10.5)
    r_foot.font.bold = True
    r_foot.font.color.rgb = RGBColor(71, 85, 105)

    doc.add_page_break()

    # ==========================
    # TRANG 2: LỜI CẢM ƠN
    # ==========================
    add_chapter_title('LỜI CẢM ƠN', 'bm_thanks')
    p_tk1 = doc.add_paragraph()
    p_tk1.paragraph_format.line_spacing = 1.25
    p_tk1.paragraph_format.space_after = Pt(6)
    p_tk1.add_run('Lời đầu tiên, em xin gửi lời cảm ơn chân thành và sâu sắc nhất đến Thầy ')
    r_gv = p_tk1.add_run('Trần Mạnh Tường')
    r_gv.bold = True
    r_gv.font.color.rgb = RGBColor(192, 57, 43)
    p_tk1.add_run(', giảng viên trực tiếp giảng dạy và tận tình hướng dẫn môn học Dữ Liệu Lớn (BigData). Trong suốt quá trình học tập và hoàn thiện đồ án, Thầy đã luôn dành trọn tâm huyết truyền đạt những kiến thức chuyên sâu về công nghệ cùng những góc nhìn thực tiễn hay.')

    p_tk2 = doc.add_paragraph()
    p_tk2.paragraph_format.line_spacing = 1.25
    p_tk2.paragraph_format.space_after = Pt(6)
    p_tk2.add_run('Em xin bày tỏ lòng biết ơn sâu sắc đến ')
    r_sic = p_tk2.add_run('Chương trình Samsung Innovation Campus (SIC)')
    r_sic.bold = True
    r_sic.font.color.rgb = RGBColor(192, 57, 43)
    p_tk2.add_run(' – đơn vị đã dày công thiết kế, xây dựng chương trình đào tạo Dữ liệu lớn thực chiến và trao tặng suất học bổng quý giá, mở ra cơ hội tiếp cận nền tảng công nghệ Big Data tiên tiến cho người học.')

    p_tk3 = doc.add_paragraph()
    p_tk3.paragraph_format.line_spacing = 1.25
    p_tk3.paragraph_format.space_after = Pt(6)
    p_tk3.add_run('Em xin trân trọng cảm ơn Ban Giám hiệu cùng Quý Thầy/Cô ')
    r_ufm = p_tk3.add_run('Trường Đại học Tài chính - Marketing (UFM)')
    r_ufm.bold = True
    r_ufm.font.color.rgb = RGBColor(16, 44, 87)
    p_tk3.add_run(' đã chu đáo tổ chức khóa đào tạo BigData UFM_BD2 với môi trường học thuật chuyên nghiệp và sự hỗ trợ tận tâm trong suốt quá trình học tập.')

    p_tk4 = doc.add_paragraph()
    p_tk4.paragraph_format.line_spacing = 1.25
    p_tk4.paragraph_format.space_after = Pt(6)
    p_tk4.add_run('Đặc biệt, em xin gửi lời tri ân chân thành đến Ban Giám hiệu và Quý Thầy/Cô ')
    r_umt = p_tk4.add_run('Trường Đại học Quản lý và Công nghệ TPHCM (UMT)')
    r_umt.bold = True
    r_umt.font.color.rgb = RGBColor(16, 44, 87)
    p_tk4.add_run(' – ngôi trường em đang theo học, đã luôn tạo điều kiện thuận lợi, hỗ trợ và là cầu nối vững chắc mang lại cho em cơ hội quý báu được tiếp cận và nhận suất học bổng ý nghĩa này để phát triển năng lực chuyên môn.')

    p_tk5 = doc.add_paragraph()
    p_tk5.paragraph_format.line_spacing = 1.25
    p_tk5.paragraph_format.space_after = Pt(6)
    p_tk5.add_run('Dù bản thân đã dành nhiều tâm huyết nghiên cứu để hoàn thiện đồ án, song bài báo cáo chắc chắn khó tránh khỏi những thiếu sót. Em rất mong tiếp tục nhận được những nhận xét, góp ý và chỉ dẫn quý báu từ Thầy để giải pháp ngày càng hoàn thiện hơn.')

    p_tk6 = doc.add_paragraph()
    p_tk6.paragraph_format.space_after = Pt(12)
    p_tk6.add_run('Kính chúc Thầy dồi dào sức khỏe, luôn tràn đầy niềm vui, hạnh phúc và gặt hái thêm nhiều thành công rực rỡ trong sự nghiệp giáo dục và nghiên cứu!').italic = True

    p_sign = doc.add_paragraph()
    p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sign.paragraph_format.space_after = Pt(12)
    r_s1 = p_sign.add_run('TP. Hồ Chí Minh, ngày 22 tháng 10 năm 2026\nSinh viên thực hiện\n')
    r_s1.font.size = Pt(11)
    r_s2 = p_sign.add_run('Đinh Nguyễn Huyền Trang')
    r_s2.font.bold = True
    r_s2.font.size = Pt(11.5)
    r_s2.font.color.rgb = RGBColor(16, 44, 87)

    # Khung Lưu ý học thuật & Miễn trừ trách nhiệm (Academic Disclaimer Callout Box) đặt trang trọng ở chân Trang 2
    disc_table = doc.add_table(rows=1, cols=1)
    disc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    disc_table.autofit = False
    disc_cell = disc_table.rows[0].cells[0]
    disc_cell.width = Inches(5.20)
    
    tblPr_disc = disc_table._tbl.tblPr
    for old_w in tblPr_disc.findall(qn('w:tblW')):
        tblPr_disc.remove(old_w)
    for old_l in tblPr_disc.findall(qn('w:tblLayout')):
        tblPr_disc.remove(old_l)
    tblPr_disc.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr_disc.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="7488" w:type="dxa"/>'))
    
    tcPr_disc = disc_cell._tc.get_or_add_tcPr()
    tcBorders_disc = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="none"/>\n'
        f'  <w:left w:val="single" w:sz="24" w:space="0" w:color="475569"/>\n'
        f'  <w:bottom w:val="none"/>\n'
        f'  <w:right w:val="none"/>\n'
        f'</w:tcBorders>'
    )
    tcPr_disc.append(tcBorders_disc)
    set_cell_background(disc_cell, 'F8FAFC')
    set_cell_margins(disc_cell, top=60, bottom=60, left=90, right=70)

    p_disc_t = disc_cell.paragraphs[0]
    p_disc_t.paragraph_format.space_before = Pt(0)
    p_disc_t.paragraph_format.space_after = Pt(2)
    p_disc_t.paragraph_format.line_spacing = 1.1
    r_disc_title = p_disc_t.add_run('⚖️ LƯU Ý HỌC THUẬT & MIỄN TRỪ TRÁCH NHIỆM (ACADEMIC DISCLAIMER):')
    r_disc_title.font.name = 'Times New Roman'
    r_disc_title.font.size = Pt(8.5)
    r_disc_title.font.bold = True
    r_disc_title.font.color.rgb = RGBColor(51, 65, 85)

    p_disc_b = disc_cell.add_paragraph()
    p_disc_b.paragraph_format.space_before = Pt(0)
    p_disc_b.paragraph_format.space_after = Pt(0)
    p_disc_b.paragraph_format.line_spacing = 1.15
    r_disc_body = p_disc_b.add_run(
        'Báo cáo và đề tài nghiên cứu này được thực hiện hoàn toàn phục vụ mục đích học thuật trong '
        'khuôn khổ môn học Dữ Liệu Lớn (BigData) thuộc Chương trình Samsung Innovation Campus (SIC). '
        'Toàn bộ số liệu và kịch bản phân tích được xây dựng trên bộ dữ liệu chuẩn hóa chuỗi cung ứng '
        'quốc tế DataCo Smart Supply Chain kết hợp dữ liệu mô phỏng doanh nghiệp (Synthetic Benchmark), '
        'không sử dụng dữ liệu bảo mật nội bộ và không đại diện cho phát ngôn chính thức của Tập đoàn Samsung Electronics.'
    )
    r_disc_body.font.name = 'Times New Roman'
    r_disc_body.font.size = Pt(8.0)
    r_disc_body.font.italic = True
    r_disc_body.font.color.rgb = RGBColor(71, 85, 105)

    doc.add_page_break()

    # ==========================
    # TRANG 3: THÔNG TIN CHUNG VỀ ĐỀ TÀI & PHÂN CÔNG NHIỆM VỤ
    # ==========================
    add_chapter_title('THÔNG TIN CHUNG VỀ ĐỀ TÀI & PHÂN CÔNG NHIỆM VỤ', 'bm_general_info')
    
    # BỎ DÒNG MÃ SỐ ĐỀ TÀI theo chỉ đạo người dùng; đề mục đậm ở trên, diễn giải xuống dòng
    add_bullet('Tên đề tài nghiên cứu: ', 'Dự Đoán Rủi Ro Giao Hàng Trễ (Late Delivery Risk Prediction) Trong Chuỗi Cung Ứng Thiết Bị Điện Tử Toàn Cầu Của Samsung Electronics')
    add_bullet('Đường dẫn Databricks Notebook: ', 'File thực thi chính thức Do_An_BigData_Late_Delivery_Databricks.ipynb (Nền tảng Databricks Lakehouse)')
    add_bullet('Đường dẫn tập dữ liệu nguồn: ', 'DataCo Smart Supply Chain Dataset (Kaggle Benchmark) & Enterprise Synthetic Dataset (500.000 dòng dữ liệu, 22 thuộc tính)')
    add_bullet('Đường dẫn Dashboard Trực tuyến: ', 'https://deal-college-themes-newly.trycloudflare.com (Truy cập trực tiếp trên mọi thiết bị)')

    add_section_h2('Bảng phân công nhiệm vụ và mức độ hoàn thành', 'bm_tbl11')
    table_alloc = doc.add_table(rows=1, cols=5)
    h_al = table_alloc.rows[0].cells
    h_al[0].text = 'STT'
    h_al[1].text = 'Họ và tên'
    h_al[2].text = 'MSSV'
    h_al[3].text = 'Nhiệm vụ đảm nhiệm chính'
    h_al[4].text = 'Đóng góp'
    for c in h_al:
        set_cell_background(c, '102C57')
        
    alloc_data = [
        ('1', 'Đinh Nguyễn Huyền Trang', '2403700115', 'Thực hiện toàn bộ báo cáo', '100%')
    ]
    for stt, name, mssv, task, rate in alloc_data:
        r_c = table_alloc.add_row().cells
        r_c[0].text = stt
        r_c[1].text = name
        r_c[2].text = mssv
        r_c[3].text = task
        r_c[4].text = rate
        r_c[1].paragraphs[0].runs[0].font.bold = True
        
    format_academic_table(table_alloc, [0.45, 1.65, 1.00, 2.10, 0.75], [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER])

    doc.add_page_break()

    # ==========================
    # TRANG 4: MỤC LỤC BÁO CÁO TIỂU LUẬN (GẮN LINK HYPERLINK CLICKABLE ĐẦY ĐỦ)
    # ==========================
    add_chapter_title('MỤC LỤC BÁO CÁO TIỂU LUẬN', 'bm_toc')

    # Cây mục lục chuẩn xác 20 trang, gắn Hyperlink clickable
    toc_items = [
        ('LỜI CẢM ƠN', 2, 1, 'bm_thanks'),
        ('THÔNG TIN CHUNG VỀ ĐỀ TÀI & PHÂN CÔNG NHIỆM VỤ', 3, 1, 'bm_general_info'),
        ('MỤC LỤC BÁO CÁO TIỂU LUẬN', 4, 1, 'bm_toc'),
        ('DANH MỤC BẢNG BIỂU & HÌNH ẢNH', 5, 1, 'bm_list_tbl_fig'),
        ('CHƯƠNG 1: TÍNH CẤP THIẾT CỦA ĐỀ TÀI & BÀI TOÁN KINH DOANH', 6, 1, 'bm_ch1'),
        ('1.1. Bối cảnh chuỗi cung ứng thiết bị điện tử toàn cầu của Samsung Electronics', 6, 2, 'bm_sec11'),
        ('1.2. Nỗi đau nghiệp vụ (Pain Points) & Mục tiêu giải pháp Dữ Liệu Lớn', 7, 2, 'bm_sec12'),
        ('1.3. Ghi chú về nguồn gốc và tính chất của bộ dữ liệu (Data Source Note)', 8, 2, 'bm_sec13'),
        ('1.4. Phân tích đặc tính Dữ liệu lớn theo mô hình 5Vs (Big Data 5Vs Framework)', 8, 2, 'bm_sec14'),
        ('1.5. Mô tả tập dữ liệu và từ điển biến cốt lõi (Data Dictionary)', 9, 2, 'bm_sec15'),
        ('CHƯƠNG 2: KIẾN TRÚC MEDALLION LAKEHOUSE & BRONZE LAYER', 10, 1, 'bm_ch2'),
        ('2.1. Tổng quan Kiến trúc Medallion Lakehouse 3 tầng', 10, 2, 'bm_sec21'),
        ('2.2. Nạp dữ liệu vào DBFS và khởi tạo Bronze Delta Table', 10, 2, 'bm_sec22'),
        ('CHƯƠNG 3: LÀM SẠCH SILVER & PHÂN TÍCH SPARK SQL', 11, 1, 'bm_ch3'),
        ('3.1. Tiền xử lý dữ liệu & Phòng ngừa rò rỉ dữ liệu (Data Leakage Prevention)', 11, 2, 'bm_sec31'),
        ('3.2. Phân tích khám phá và tính toán chỉ số kinh doanh bằng Spark SQL', 11, 2, 'bm_sec32'),
        ('CHƯƠNG 4: XÂY DỰNG MÔ HÌNH HỌC MÁY SPARK MLLIB & GOLD LAYER', 14, 1, 'bm_ch4'),
        ('4.1. Thiết kế Spark MLlib Pipeline phân tán', 14, 2, 'bm_sec41'),
        ('4.2. Huấn luyện và Đánh giá Mô hình Thực nghiệm trên Databricks', 14, 2, 'bm_sec42'),
        ('4.3. Bảng Gold và Cảnh báo Lô hàng Giá trị cao bị Nguy cơ Trễ hạn', 15, 2, 'bm_sec43'),
        ('4.4. Thử nghiệm Dự báo Thời gian thực cho Lô hàng Mới Xuất xưởng', 15, 2, 'bm_sec44'),
        ('4.5. Phân tích Tầm quan trọng của các Đặc trưng (Feature Importances)', 16, 2, 'bm_sec45'),
        ('4.6. Triển khai Hệ thống Dashboard Điều hành Chuỗi Cung ứng (SCM Control Tower)', 17, 2, 'bm_sec46'),
        ('CHƯƠNG 5: Ý NGHĨA KINH DOANH & KHUYẾN NGHỊ QUẢN TRỊ', 19, 1, 'bm_ch5'),
        ('5.1. Đánh giá tác động tài chính và hiệu quả vận hành chuỗi cung ứng', 19, 2, 'bm_sec51'),
        ('5.2. Ba chiến lược hành động đề xuất cho Ban Giám đốc Chuỗi cung ứng', 19, 2, 'bm_sec52'),
        ('5.3. Những hạn chế còn tồn tại và bài học kinh nghiệm thu nhận', 20, 2, 'bm_sec53'),
        ('TÀI LIỆU THAM KHẢO & PHỤ LỤC DỰ ÁN', 20, 1, 'bm_ref')
    ]

    for title, pg, lvl, bm in toc_items:
        add_toc_item_linked(title, pg, lvl, bm)

    doc.add_page_break()

    # ==========================
    # TRANG 5: DANH MỤC BẢNG BIỂU & HÌNH ẢNH (GẮN LINK HYPERLINK CLICKABLE)
    # ==========================
    add_chapter_title('DANH MỤC BẢNG BIỂU & HÌNH ẢNH', 'bm_list_tbl_fig')

    add_section_h2('DANH MỤC BẢNG BIỂU')

    tables_list = [
        ('Bảng 1.1: Bảng phân công nhiệm vụ và mức độ hoàn thành', 3, 'bm_tbl11'),
        ('Bảng 1.4: Phân tích đặc tính Dữ liệu lớn theo mô hình 5Vs (Big Data 5Vs Framework)', 8, 'bm_tbl14'),
        ('Bảng 1.5: Từ điển 11 biến số cốt lõi trong chuỗi cung ứng (Data Dictionary)', 9, 'bm_tbl15'),
        ('Bảng 3.1: Tỷ lệ trễ hạn theo phương thức vận chuyển', 11, 'bm_tbl31'),
        ('Bảng 3.2: So sánh tỷ lệ trễ hạn giữa các đơn vị vận tải đối tác 3PL', 12, 'bm_tbl32'),
        ('Bảng 3.3: Mối quan hệ giữa cảnh báo cảm biến IoT và nguy cơ giao trễ', 12, 'bm_tbl33'),
        ('Bảng 3.4: Xếp hạng rủi ro trễ hạn bằng Window Function (DENSE_RANK) theo cơ sở sản xuất', 13, 'bm_tbl34'),
        ('Bảng 4.1: So sánh hiệu năng các thuật toán học máy phân tán trên Spark MLlib', 14, 'bm_tbl41'),
        ('Bảng 4.1b: Ma trận nhầm lẫn (Confusion Matrix) của mô hình Random Forest', 14, 'bm_tbl41b'),
        ('Bảng 4.2: Quản trị các lô hàng giá trị cao trích xuất từ tầng Gold Delta Table', 15, 'bm_tbl42'),
        ('Bảng 4.3: Trọng số tầm quan trọng của Top 10 đặc trưng (Feature Importances)', 16, 'bm_tbl43'),
    ]

    for t_title, t_pg, t_bm in tables_list:
        add_list_item_linked(t_title, t_pg, t_bm)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    add_section_h2('DANH MỤC HÌNH ẢNH')

    figures_list = [
        ('Hình 3.1: Biểu đồ tỷ lệ trễ hạn theo phương thức vận chuyển trích xuất từ Databricks', 11, 'bm_fig31'),
        ('Hình 4.1a: Biểu đồ Ma trận nhầm lẫn (Confusion Matrix Heatmap) trên 99.555 đơn kiểm thử', 14, 'bm_fig41a'),
        ('Hình 4.1: Biểu đồ Top 10 đặc trưng ảnh hưởng nhiều nhất đến rủi ro trễ hạn', 16, 'bm_fig41'),
        ('Hình 4.2: Giao diện Trung tâm Dự báo & Điều phối Đơn hàng (Tab 1: Live Simulator)', 17, 'bm_fig42'),
        ('Hình 4.3: Bảng Quản trị Lô hàng Giá trị cao trích xuất từ tầng Gold Delta Table (Tab 2)', 17, 'bm_fig43'),
        ('Hình 4.4: Bảng Điều khiển Trực quan hóa Số liệu Phân tích Nghiệp vụ Chuỗi cung ứng (Tab 4: Spark SQL EDA)', 18, 'bm_fig44'),
        ('Hình 4.5: Số hóa Ba Chiến lược Hành động Quản trị SCM trên Hệ thống (Tab 5)', 18, 'bm_fig45'),
    ]

    for f_title, f_pg, f_bm in figures_list:
        add_list_item_linked(f_title, f_pg, f_bm)

    doc.add_page_break()

    # ==========================
    # TRANG 6: CHƯƠNG 1 (PHẦN 1.1)
    # ==========================
    add_chapter_title('CHƯƠNG 1: TÍNH CẤP THIẾT CỦA ĐỀ TÀI & BÀI TOÁN KINH DOANH', 'bm_ch1')
    
    add_section_h2('1.1. Bối cảnh chuỗi cung ứng thiết bị điện tử toàn cầu của Samsung Electronics', 'bm_sec11')
    p1 = doc.add_paragraph()
    p1.add_run('Ngành công nghiệp sản xuất và xuất khẩu thiết bị điện tử công nghệ cao giữ vai trò "huyết mạch" trong nền kinh tế Việt Nam. Trong đó, Tập đoàn Samsung Electronics là nhà đầu tư trực tiếp nước ngoài (FDI) lớn nhất với các siêu tổ hợp nhà máy quy mô toàn cầu: SEVT (Thái Nguyên), SEV (Bắc Ninh) và SEHC (Khu Công nghệ cao TP.HCM). Hiện nay, hơn 50% sản lượng điện thoại thông minh và thiết bị thông minh của Samsung trên toàn cầu được sản xuất và xuất khẩu trực tiếp từ Việt Nam đi hơn 120 quốc gia và vùng lãnh thổ, đóng góp gần 20% tổng kim ngạch xuất khẩu của cả nước.')

    p2 = doc.add_paragraph()
    p2.add_run('Chuỗi cung ứng toàn cầu của Samsung Electronics sở hữu 4 đặc thù vận hành khắt khe mà ít ngành công nghiệp nào có được:')
    add_bullet('Giá trị hàng hóa đơn vị cực lớn: ', 'Mỗi pallet thiết bị Flagship (Galaxy S26 Ultra, Galaxy Z Fold) hoặc thùng wafer bán dẫn 3nm Exynos SoC có giá trị từ vài trăm nghìn đến nửa triệu USD. Chi phí bảo hiểm, rủi ro mất mát và chi phí vốn lưu động bị "đóng băng" trên hành trình vận chuyển liên lục địa tạo ra áp lực tài chính khổng lồ.')
    add_bullet('Vòng đời sản phẩm (Product Lifecycle) siêu ngắn: ', 'Thiết bị điện tử tiêu dùng giảm giá trị thương mại nhanh chóng theo từng tuần. Đặc biệt, các đợt phát hành sản phẩm đồng loạt toàn cầu (Global Launching) đòi hỏi hàng hóa phải có mặt tại các đại lý đúng ngày giờ cam kết; bất kỳ sự chậm trễ nào cũng làm sụt giảm nghiêm trọng doanh thu và thị phần trước các đối thủ cạnh tranh.')
    add_bullet('Mạng lưới phân phối liên lục địa đa phương thức phức tạp: ', 'Hàng hóa xuất phát từ các nhà máy tại Việt Nam phải trải qua hành trình từ 8.000 đến 15.000 km qua nhiều chặng trung chuyển (Air Direct, Air Consolidated, Ocean FCL) kết hợp các hãng vận tải đối tác lớn (Samsung SDS Cello, DHL, UPS, FedEx) để đến các thị trường trọng điểm như Bắc Mỹ, Tây Âu, Đông Á.')
    add_bullet('Ràng buộc cam kết chất lượng dịch vụ (SLA) nghiêm ngặt: ', 'Các hợp đồng phân phối B2B với những chuỗi bán lẻ quốc tế (Best Buy, Amazon) và các nhà mạng viễn thông lớn đều quy định mức phạt vi phạm giao trễ từ 5% đến 10% giá trị lô hàng đối với mỗi tuần giao trễ, kèm theo nguy cơ bị hạ xếp hạng nhà cung ứng ưu tiên.')

    doc.add_page_break()

    # ==========================
    # TRANG 7: CHƯƠNG 1 (PHẦN 1.2)
    # ==========================
    add_section_h2('1.2. Nỗi đau nghiệp vụ (Pain Points) & Mục tiêu giải pháp Dữ Liệu Lớn', 'bm_sec12')
    add_section_h3('1.2.1. Nỗi đau nghiệp vụ & Những rào cản vận hành cốt lõi')
    add_bullet_multiline(
        'Tắc nghẽn chuỗi logistics xuyên biên giới và rủi ro ngoại quan:',
        'Thời gian vận chuyển thực tế thường xuyên bị kéo dài do tình trạng nghẽn cầu bến tại các cụm cảng quốc tế (Rotterdam, Los Angeles), sự chậm trễ trong quy trình thông quan hải quan hàng công nghệ cao, các biến cố thời tiết cực đoan và quy định kiểm định an toàn nghiêm ngặt đối với pin lithium-ion theo tiêu chuẩn IATA.'
    )
    add_bullet_multiline(
        'Sự phân mảnh dữ liệu và phản ứng thụ động:',
        'Dữ liệu vận chuyển bị phân tán rải rác trên nhiều hệ thống ERP nội bộ, hệ thống quản lý kho (WMS), hệ thống quản lý vận tải (TMS) của các đối tác 3PL và luồng tín hiệu cảm biến IoT (nhiệt độ, va đập). Các hệ thống quản trị truyền thống chỉ mang tính chất "báo cáo quá khứ" (Descriptive): chỉ phát hiện và ghi nhận sự cố khi kiện hàng đã quá hạn giao, đẩy doanh nghiệp vào thế bị động chữa cháy và đối mặt với các khoản phạt hợp đồng đắt đỏ.'
    )
    add_bullet_multiline(
        'Sự bất lực của các công cụ xử lý dữ liệu truyền thống:',
        'Với quy mô hàng trăm nghìn vận đơn phát sinh liên tục mỗi quý cùng hàng triệu thông điệp cảm biến telemetry IoT, các công cụ bảng tính cá nhân như Microsoft Excel hoàn toàn bị tê liệt (giới hạn 1 triệu dòng, không có khả năng tính toán song song, dễ treo máy và mất dữ liệu).'
    )

    add_section_h3('1.2.2. Mục tiêu giải pháp: Ứng dụng Nền tảng Dữ Liệu Lớn Databricks Lakehouse')
    add_bullet_multiline(
        'Xây dựng Data Pipeline phân tán chuẩn Medallion:',
        'Thiết lập quy trình nạp, xử lý và lưu trữ dữ liệu tự động theo kiến trúc 3 tầng Bronze (dữ liệu thô), Silver (dữ liệu sạch đã khử rò rỉ), và Gold (dữ liệu đặc trưng phục vụ Machine Learning và báo cáo điều hành).'
    )
    add_bullet_multiline(
        'Phân tích khám phá và trích xuất chỉ số nghiệp vụ thông minh bằng Spark SQL:',
        'Khai thác các kỹ thuật SQL nâng cao (Window Functions, Aggregate Functions) để bóc tách các điểm nghẽn vận tải, định vị các tuyến đường có rủi ro trễ hạn cao nhất và định lượng tác động của sự cố cảm biến IoT.'
    )
    add_bullet_multiline(
        'Huấn luyện mô hình học máy phân tán (Distributed Machine Learning):',
        'Xây dựng pipeline Spark MLlib (Random Forest, Gradient-Boosted Trees) có khả năng dự báo xác suất giao hàng trễ ngay từ thời điểm tạo vận đơn tại cửa kho xưởng.'
    )
    add_bullet_multiline(
        'Số hóa cơ chế ra quyết định và điều phối thông minh:',
        'Đề xuất 3 chiến lược hành động quản trị cụ thể (Điều hướng đơn hàng động, Cảnh báo sớm đối tác bán lẻ trước 48h, Bố trí kho đệm vệ tinh khu vực) và triển khai bảng điều khiển tương tác (Dashboard) hỗ trợ Ban Giám đốc Chuỗi cung ứng ra quyết định thời gian thực.'
    )

    doc.add_page_break()

    # ==========================
    # TRANG 8: CHƯƠNG 1 (PHẦN 1.3 & 1.4 - BẢNG 1.4 5Vs)
    # ==========================
    add_section_h2('1.3. Ghi chú về nguồn gốc và tính chất của bộ dữ liệu (Data Source Note)', 'bm_sec13')
    p_note = doc.add_paragraph()
    p_note.add_run('Nhằm đảm bảo tính minh bạch học thuật và tuân thủ các quy định về đạo đức nghiên cứu dữ liệu, tác giả làm rõ nguồn gốc tập dữ liệu sử dụng trong đồ án:')
    add_bullet_multiline(
        'Tính bảo mật doanh nghiệp (Confidentiality & Trade Secret):',
        'Toàn bộ dữ liệu vận hành nội bộ, danh sách khách hàng và bí mật kinh doanh thực tế của Tập đoàn Samsung Electronics đều được bảo vệ nghiêm ngặt theo chính sách an ninh thông tin toàn cầu và không được phép công khai ra bên ngoài.'
    )
    add_bullet_multiline(
        'Phương pháp luận xây dựng dữ liệu (Enterprise Simulation Methodology):',
        'Đề tài áp dụng phương pháp tạo lập bộ dữ liệu mô phỏng học thuật chuẩn hóa (Synthetic Benchmark Dataset) theo quy chuẩn nghiên cứu quốc tế, mở rộng từ bộ dữ liệu chuỗi cung ứng chuẩn DataCo Global Supply Chain (được kiểm chứng và sử dụng rộng rãi trong các nghiên cứu Logistics).'
    )
    add_bullet_multiline(
        'Cơ sở thực tiễn và tính chân thực cao:',
        'Tập dữ liệu phản ánh chính xác cấu trúc vận hành thực tế của Samsung tại Việt Nam: các nhà máy xuất xứ (SEVT Thái Nguyên, SEV Bắc Ninh, SEHC TP.HCM), danh mục thiết bị công nghệ cao (Flagship Smartphone, Wafer bán dẫn, Màn hình OLED), phương thức vận tải liên lục địa và luồng tín hiệu cảm biến IoT (va đập, nhiệt độ).'
    )
    add_bullet_multiline(
        'Chuẩn mực đối chiếu học thuật:',
        'Bộ dữ liệu được chuẩn hóa tương thích với các bài toán Logistics Benchmark trên Kaggle và các nghiên cứu khoa học quốc tế uy tín, tạo điều kiện thuận lợi cho việc kiểm chứng và so sánh độ chính xác của các thuật toán học máy.'
    )

    add_section_h2('1.4. Phân tích đặc tính Dữ liệu lớn theo mô hình 5Vs (Big Data 5Vs Framework)', 'bm_sec14')
    add_section_h3('Bảng 1.4: Phân tích đặc tính Dữ liệu lớn theo mô hình 5Vs (Big Data 5Vs Framework)', 'bm_tbl14')
    table_5v = doc.add_table(rows=1, cols=2)
    h_5v = table_5v.rows[0].cells
    h_5v[0].text = 'Đặc tính 5Vs'
    h_5v[1].text = 'Biểu hiện cụ thể trong Chuỗi cung ứng Samsung Electronics'
    for c in h_5v:
        set_cell_background(c, '102C57')

    five_vs_data = [
        ('Khối lượng (Volume)', 'Quy mô 500.000 dòng dữ liệu vận đơn chi tiết (133.5 MB dạng CSV nén, hơn 500 MB dạng giải nén), vượt quá khả năng xử lý của bảng tính Excel truyền thống, đòi hỏi năng lực tính toán phân tán của Apache Spark.'),
        ('Tốc độ (Velocity)', 'Luồng dữ liệu xuất kho và tín hiệu cảm biến IoT (Shock & Thermal Alerts) phát sinh liên tục theo thời gian thực từ 3 siêu nhà máy với tần suất hàng nghìn sự kiện mỗi phút.'),
        ('Đa dạng (Variety)', 'Tích hợp dữ liệu có cấu trúc (bảng đơn hàng ERP, thông số hải quan), bán cấu trúc (chuỗi telemetry JSON từ cảm biến IoT) và phi cấu trúc (nhật ký ghi chú sự cố thời tiết).'),
        ('Độ tin cậy (Veracity)', 'Dữ liệu thô tồn tại 8.420 giá trị khuyết thiếu ở các trường thông số vận hành và nguy cơ rò rỉ dữ liệu tương lai (Data Leakage) cần được tiền xử lý và khử nhiễu nghiêm ngặt.'),
        ('Giá trị (Value)', 'Chuyển hóa dữ liệu thô thành mô hình dự báo trễ hạn đạt ROC-AUC > 0.88, giúp tiết kiệm ước tính 21,5 - 30,1 triệu USD chi phí phạt vi phạm hợp đồng SLA mỗi năm.')
    ]
    for k, v in five_vs_data:
        r_cells = table_5v.add_row().cells
        r_cells[0].text = k
        r_cells[1].text = v
        r_cells[0].paragraphs[0].runs[0].font.bold = True

    # Độ rộng cột tối ưu vừa khít nội dung: [1.45, 4.65] = 6.10 in
    format_academic_table(table_5v, [1.45, 4.65], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT])

    doc.add_page_break()

    # ==========================
    # TRANG 9: CHƯƠNG 1 (PHẦN 1.5 - BẢNG 1.5 TỪ ĐIỂN DỮ LIỆU)
    # ==========================
    add_section_h2('1.5. Mô tả tập dữ liệu và từ điển biến cốt lõi (Data Dictionary)', 'bm_sec15')
    p_desc = doc.add_paragraph()
    p_desc.add_run('Tập dữ liệu bao gồm 500.000 dòng giao dịch và 22 trường thuộc tính. Dưới đây là 11 biến số cốt lõi tham gia trực tiếp vào quá trình phân tích và huấn luyện mô hình:')
    add_section_h3('Bảng 1.5: Từ điển 11 biến số cốt lõi trong chuỗi cung ứng (Data Dictionary)', 'bm_tbl15')

    table_dict = doc.add_table(rows=1, cols=4)
    h_d = table_dict.rows[0].cells
    h_d[0].text = 'Tên trường thuộc tính'
    h_d[1].text = 'Kiểu dữ liệu'
    h_d[2].text = 'Ý nghĩa kinh doanh'
    h_d[3].text = 'Vai trò trong ML'
    for c in h_d:
        set_cell_background(c, '102C57')

    dict_data = [
        ('Shipment_ID', 'String', 'Mã định danh duy nhất của từng kiện hàng xuất xưởng', 'Metadata ID'),
        ('Origin_Facility', 'String', 'Nhà máy sản xuất xuất phát (SEVT, SEV, SEHC)', 'Feature (Categorical)'),
        ('Destination_Market', 'String', 'Thị trường đích tiếp nhận (Bắc Mỹ, Tây Âu, Đông Á, ASEAN...)', 'Feature (Categorical)'),
        ('Product_Category', 'String', 'Dòng sản phẩm xuất khẩu (Flagship Smartphone, Wafer, OLED...)', 'Feature (Categorical)'),
        ('Product_Value_USD', 'Double', 'Giá trị thương mại khai báo của kiện hàng (USD)', 'Feature (Numeric)'),
        ('Shipping_Mode', 'String', 'Phương thức vận tải (Air Direct, Air Consolidated, Ocean FCL...)', 'Feature (Categorical)'),
        ('Carrier_Partner', 'String', 'Hãng vận chuyển đảm nhiệm (Samsung SDS Cello, DHL, UPS, FedEx)', 'Feature (Categorical)'),
        ('Distance_KM', 'Double', 'Cự ly địa lý từ cơ sở sản xuất đến thị trường đích (km)', 'Feature (Numeric)'),
        ('Shock_Alert_Flag', 'Integer', 'Cờ cảnh báo cảm biến IoT phát hiện va đập vượt ngưỡng (0: Không, 1: Có)', 'Feature (Binary IoT)'),
        ('Thermal_Alert_Flag', 'Integer', 'Cờ cảnh báo cảm biến IoT phát hiện nhiệt độ quá ngưỡng (0: Không, 1: Có)', 'Feature (Binary IoT)'),
        ('Late_Delivery_Risk', 'Integer', 'Nhãn mục tiêu: Kiện hàng bị giao trễ hạn thực tế (0: Đúng hạn, 1: Trễ)', 'Target Label (Y)')
    ]
    for col_n, dt, mean, role in dict_data:
        r_c = table_dict.add_row().cells
        r_c[0].text = col_n
        r_c[1].text = dt
        r_c[2].text = mean
        r_c[3].text = role
        r_c[0].paragraphs[0].runs[0].font.bold = True

    # Độ rộng cột tối ưu vừa khít nội dung: [1.45, 0.80, 2.65, 1.20] = 6.10 in
    format_academic_table(table_dict, [1.45, 0.80, 2.65, 1.20], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER])

    doc.add_page_break()

    # ==========================
    # TRANG 10: CHƯƠNG 2 (PHẦN 2.1 & 2.2 - KIẾN TRÚC MEDALLION & NẠP BRONZE)
    # ==========================
    add_chapter_title('CHƯƠNG 2: KIẾN TRÚC MEDALLION LAKEHOUSE & BRONZE LAYER', 'bm_ch2')
    add_section_h2('2.1. Tổng quan Kiến trúc Medallion Lakehouse 3 tầng', 'bm_sec21')
    p_med = doc.add_paragraph()
    p_med.add_run('Dự án áp dụng mô hình kiến trúc Medallion Lakehouse chuẩn mực do Databricks đề xuất, nhằm đảm bảo chất lượng dữ liệu tăng dần qua từng bước xử lý:')
    add_bullet('Bronze Layer (Raw Ingestion): ', 'Lưu trữ tệp dữ liệu thô nguyên bản dưới định dạng Delta Lake, giữ nguyên toàn bộ lịch sử nạp dữ liệu và bổ sung metadata thời gian nạp.')
    add_bullet('Silver Layer (Cleaned & Curated): ', 'Dữ liệu sau khi làm sạch bằng PySpark, lọc bỏ các dòng dữ liệu không hợp lệ, chuẩn hóa các trường thông số và đặc biệt là loại bỏ triệt để các biến gây rò rỉ dữ liệu tương lai.')
    add_bullet('Gold Layer (ML & Business Insights): ', 'Bảng dữ liệu đặc trưng đã qua tiền xử lý bởi Spark MLlib Pipeline, lưu trữ kết quả phân loại rủi ro trễ hạn và cung cấp dữ liệu cho bảng điều khiển Dashboard.')

    add_section_h2('2.2. Nạp dữ liệu vào DBFS và khởi tạo Bronze Delta Table', 'bm_sec22')
    p_ingest = doc.add_paragraph()
    p_ingest.add_run('Tệp dữ liệu Samsung_Electronics_Supply_Chain_500K.csv được tải lên hệ thống lưu trữ phân tán Databricks File System (DBFS) và nạp vào bảng Bronze Delta Table thông qua đoạn mã PySpark tối ưu hóa:')

    add_code_block(
        '# Đọc dữ liệu từ DBFS và ghi vào Bronze Delta Table\n'
        'raw_df = spark.read.format("csv") \\\n'
        '    .option("header", "true") \\\n'
        '    .option("inferSchema", "true") \\\n'
        '    .load("/FileStore/tables/Samsung_Electronics_Supply_Chain_500K.csv")\n'
        '\n'
        'raw_df.write.format("delta") \\\n'
        '    .mode("overwrite") \\\n'
        '    .saveAsTable("samsung_logistics_bronze")'
    )

    p_verify = doc.add_paragraph()
    p_verify.add_run('Sau khi thực thi lệnh nạp dữ liệu, hệ thống xác nhận bảng samsung_logistics_bronze đã lưu trữ trọn vẹn 500.000 dòng dữ liệu với 22 cột thuộc tính nguyên bản.')

    doc.add_page_break()

    # ==========================
    # TRANG 11: CHƯƠNG 3 (PHẦN 3.1 & 3.2 - BẢNG 3.1 & HÌNH 3.1 SILVER & SPARK SQL)
    # ==========================
    add_chapter_title('CHƯƠNG 3: LÀM SẠCH SILVER & PHÂN TÍCH SPARK SQL', 'bm_ch3')
    add_section_h2('3.1. Tiền xử lý dữ liệu & Phòng ngừa rò rỉ dữ liệu (Data Leakage Prevention)', 'bm_sec31')
    p_clean = doc.add_paragraph()
    p_clean.add_run('Trong bài toán học máy dự báo Logistics, một sai lầm phổ biến là đưa các trường thông tin xuất hiện sau khi giao hàng vào mô hình huấn luyện. Tại thời điểm phát hành vận đơn xuất kho, ')
    r_leak = p_clean.add_run('Actual_Transit_Days')
    r_leak.bold = True
    p_clean.add_run(' (Số ngày vận chuyển thực tế) và ')
    r_leak2 = p_clean.add_run('Delay_Days')
    r_leak2.bold = True
    p_clean.add_run(' (Số ngày trễ hạn) ')
    r_leak3 = p_clean.add_run('chưa hề tồn tại')
    r_leak3.bold = True
    p_clean.add_run('. Nếu sử dụng chúng, mô hình sẽ bị rò rỉ dữ liệu tương lai (Data Leakage), đạt độ chính xác ảo 100% nhưng hoàn toàn vô dụng khi triển khai thực tế. Do đó, pipeline PySpark loại bỏ triệt để 2 trường này khỏi tập thuộc tính độc lập X và lưu bảng sạch vào cleaned_electronics_shipping_silver với 500.000 dòng.')

    add_section_h2('3.2. Phân tích khám phá và tính toán chỉ số kinh doanh bằng Spark SQL', 'bm_sec32')
    doc.add_paragraph('Thực thi các truy vấn Spark SQL nâng cao để phân tích tỷ lệ trễ hạn theo từng góc nhìn nghiệp vụ chuỗi cung ứng:')
    add_section_h3('Bảng 3.1: Tỷ lệ trễ hạn theo phương thức vận chuyển', 'bm_tbl31')

    table_mode = doc.add_table(rows=1, cols=4)
    h_m = table_mode.rows[0].cells
    h_m[0].text = 'Phương thức vận chuyển'
    h_m[1].text = 'Tổng số đơn'
    h_m[2].text = 'Số đơn trễ'
    h_m[3].text = 'Tỷ lệ trễ (%)'
    for c in h_m:
        set_cell_background(c, '102C57')

    mode_data = [
        ('Ocean Container (FCL/LCL)', '174.689', '118.995', '68,12%'),
        ('Air Standard (Consolidated)', '125.431', '68.874', '54,91%'),
        ('Cross-Border High-Speed Trucking', '99.967', '48.754', '48,77%'),
        ('Air Priority Express', '99.913', '41.344', '41,38%')
    ]
    for m_name, tot, late, pct in mode_data:
        r_c = table_mode.add_row().cells
        r_c[0].text = m_name
        r_c[1].text = tot
        r_c[2].text = late
        r_c[3].text = pct
        r_c[0].paragraphs[0].runs[0].font.bold = True

    # Độ rộng cột tối ưu vừa khít nội dung: [2.20, 1.15, 1.15, 1.10] = 5.60 in
    format_academic_table(table_mode, [2.20, 1.15, 1.15, 1.10], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER])

    add_image_with_caption(
        '03_Bao_Cao_Tieu_Luan/images/hinh_3_1_chart_shipping_mode_delay.png',
        'Hình 3.1: Biểu đồ tỷ lệ trễ hạn theo phương thức vận chuyển trích xuất từ Databricks',
        width_inches=5.2,
        bm_name='bm_fig31'
    )

    doc.add_page_break()

    # ==========================
    # TRANG 12: CHƯƠNG 3 (BẢNG 3.2 HÃNG VẬN TẢI & BẢNG 3.3 CẢM BIẾN IOT)
    # ==========================
    add_section_h3('Bảng 3.2: So sánh tỷ lệ trễ hạn giữa các đơn vị vận tải đối tác 3PL', 'bm_tbl32')
    table_carrier = doc.add_table(rows=1, cols=4)
    h_c = table_carrier.rows[0].cells
    h_c[0].text = 'Hãng vận chuyển (3PL Partner)'
    h_c[1].text = 'Tổng số đơn'
    h_c[2].text = 'Thời gian trung bình'
    h_c[3].text = 'Tỷ lệ trễ (%)'
    for c in h_c:
        set_cell_background(c, '102C57')

    carr_data = [
        ('DHL Express Global', '100.286', '6,2 giờ', '53,24%'),
        ('Samsung SDS Cello Logistics', '199.761', '6,8 giờ', '55,30%'),
        ('UPS Supply Chain Solutions', '99.975', '7,4 giờ', '56,87%'),
        ('FedEx Supply Chain', '99.978', '8,0 giờ', '57,96%')
    ]
    for c_name, cnt, hrs, pct in carr_data:
        r_c = table_carrier.add_row().cells
        r_c[0].text = c_name
        r_c[1].text = cnt
        r_c[2].text = hrs
        r_c[3].text = pct
        r_c[0].paragraphs[0].runs[0].font.bold = True

    # Độ rộng cột tối ưu vừa khít nội dung: [2.10, 1.15, 1.20, 1.15] = 5.60 in
    format_academic_table(table_carrier, [2.10, 1.15, 1.20, 1.15], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER])

    add_section_h3('Bảng 3.3: Mối quan hệ giữa cảnh báo cảm biến IoT và nguy cơ giao trễ', 'bm_tbl33')
    table_iot = doc.add_table(rows=1, cols=3)
    h_iot = table_iot.rows[0].cells
    h_iot[0].text = 'Trạng thái cảm biến IoT'
    h_iot[1].text = 'Số lượng kiện hàng'
    h_iot[2].text = 'Tỷ lệ trễ hạn (%)'
    for c in h_iot:
        set_cell_background(c, '102C57')

    iot_data = [
        ('Cảnh báo kép Va đập & Quá nhiệt (Both)', '906', '97,68%'),
        ('Chỉ cảnh báo Va đập mạnh (Shock Alert Only)', '28.988', '97,35%'),
        ('Cảm biến trạng thái bình thường (Normal)', '455.705', '55,34%'),
        ('Chỉ cảnh báo Nhiệt độ (Thermal Alert Only)', '14.401', '54,91%')
    ]
    for st, pk, pct in iot_data:
        r_c = table_iot.add_row().cells
        r_c[0].text = st
        r_c[1].text = pk
        r_c[2].text = pct
        r_c[0].paragraphs[0].runs[0].font.bold = True

    # Độ rộng cột tối ưu vừa khít nội dung: [2.70, 1.30, 1.30] = 5.30 in, khóa liền với đoạn phân tích
    format_academic_table(table_iot, [2.70, 1.30, 1.30], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER], keep_with_next_paragraph=True)

    # Đề mục chữ đậm ở dòng trên, phần giải thích chữ thường XUỐNG DÒNG
    p_iot_t = doc.add_paragraph()
    p_iot_t.paragraph_format.space_before = Pt(4)
    p_iot_t.paragraph_format.space_after = Pt(1)
    p_iot_t.paragraph_format.keep_with_next = True
    pPr_it = p_iot_t._p.get_or_add_pPr()
    pPr_it.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
    pPr_it.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))
    r_it = p_iot_t.add_run('Phân tích chuyên sâu về tác động của cảm biến IoT:')
    r_it.font.name = 'Times New Roman'
    r_it.font.size = Pt(10.5)
    r_it.bold = True
    r_it.font.color.rgb = RGBColor(24, 43, 73)

    p_iot_b = doc.add_paragraph()
    p_iot_b.paragraph_format.space_before = Pt(0)
    p_iot_b.paragraph_format.space_after = Pt(4)
    p_iot_b.paragraph_format.line_spacing = 1.15
    pPr_ib = p_iot_b._p.get_or_add_pPr()
    pPr_ib.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
    r_ib = p_iot_b.add_run('Dữ liệu thực nghiệm chứng minh khi cảm biến ghi nhận va đập mạnh (Shock Alert), tỷ lệ trễ hạn nhảy vọt đột biến từ 55,34% lên 97,35% - 97,68%. Nguyên nhân nghiệp vụ cốt lõi là do pin lithium-ion trang bị trên điện thoại thông minh (Galaxy S/Fold) và thiết bị đeo thông minh của Samsung thuộc danh mục hàng nguy hiểm đường hàng không theo quy định quốc tế IATA Dangerous Goods Regulations (DGR). Bất kỳ kiện hàng nào phát sinh tín hiệu va đập vượt ngưỡng G-force cho phép bắt buộc phải bị đình chỉ vận chuyển tại trạm trung chuyển để chuyển sang luồng cách ly kiểm định an toàn vật lý và đo kiểm dòng xả pin, gây kéo dài thời gian lưu kho ngoài kế hoạch từ 48 đến 72 giờ.')
    r_ib.font.name = 'Times New Roman'
    r_ib.font.size = Pt(10.5)

    doc.add_page_break()

    # ==========================
    # TRANG 13: CHƯƠNG 3 (BẢNG 3.4 - WINDOW FUNCTION DENSE_RANK)
    # ==========================
    add_section_h3('Bảng 3.4: Xếp hạng rủi ro trễ hạn bằng Window Function (DENSE_RANK) theo cơ sở sản xuất', 'bm_tbl34')
    table_win = doc.add_table(rows=1, cols=5)
    h_win = table_win.rows[0].cells
    h_win[0].text = 'Cơ sở xuất xưởng'
    h_win[1].text = 'Thị trường đích'
    h_win[2].text = 'Số đơn'
    h_win[3].text = 'Tỷ lệ trễ'
    h_win[4].text = 'Hạng rủi ro'
    for c in h_win:
        set_cell_background(c, '102C57')

    win_data = [
        ('SEVT (Thái Nguyên)', 'Bắc Mỹ (North America)', '46.758', '70,05%', 'Hạng 1 (Nguy cơ cao nhất)'),
        ('SEVT (Thái Nguyên)', 'Tây Âu (Western Europe)', '34.992', '61,87%', 'Hạng 2'),
        ('SEV (Bắc Ninh)', 'Bắc Mỹ (North America)', '34.981', '69,82%', 'Hạng 1 (Nguy cơ cao nhất)'),
        ('SEV (Bắc Ninh)', 'Tây Âu (Western Europe)', '26.249', '61,78%', 'Hạng 2'),
        ('SEHC (TP.HCM)', 'Bắc Mỹ (North America)', '35.042', '69,96%', 'Hạng 1 (Nguy cơ cao nhất)'),
        ('SEHC (TP.HCM)', 'Tây Âu (Western Europe)', '26.195', '61,81%', 'Hạng 2'),
        ('Toàn bộ nhà máy', 'Đông Nam Á (ASEAN)', '39.814', '38,91%', 'Hạng 6 (An toàn nhất)')
    ]
    for fac, mkt, ords, pct, rnk in win_data:
        r_c = table_win.add_row().cells
        r_c[0].text = fac
        r_c[1].text = mkt
        r_c[2].text = ords
        r_c[3].text = pct
        r_c[4].text = rnk
        r_c[0].paragraphs[0].runs[0].font.bold = True

    # Độ rộng cột tối ưu vừa khít nội dung: [1.40, 2.00, 0.75, 0.85, 1.10] = 6.10 in, khóa liền với đoạn phân tích
    format_academic_table(table_win, [1.40, 2.00, 0.75, 0.85, 1.10], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER], keep_with_next_paragraph=True)

    # Đề mục chữ đậm ở dòng trên, phần giải thích chữ thường XUỐNG DÒNG (chuẩn theo ảnh phản hồi)
    p_win_t = doc.add_paragraph()
    p_win_t.paragraph_format.space_before = Pt(4)
    p_win_t.paragraph_format.space_after = Pt(1)
    p_win_t.paragraph_format.keep_with_next = True
    pPr_wt = p_win_t._p.get_or_add_pPr()
    pPr_wt.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
    pPr_wt.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))
    r_wt = p_win_t.add_run('Phân tích kết quả xếp hạng định tuyến Spark SQL:')
    r_wt.font.name = 'Times New Roman'
    r_wt.font.size = Pt(10.5)
    r_wt.bold = True
    r_wt.font.color.rgb = RGBColor(24, 43, 73)

    p_win_b = doc.add_paragraph()
    p_win_b.paragraph_format.space_before = Pt(0)
    p_win_b.paragraph_format.space_after = Pt(4)
    p_win_b.paragraph_format.line_spacing = 1.15
    pPr_wb = p_win_b._p.get_or_add_pPr()
    pPr_wb.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
    r_wb = p_win_b.add_run('Kỹ thuật Spark SQL Window Function DENSE_RANK() phân vùng theo từng cơ sở sản xuất đã bóc tách rõ nét sự chênh lệch rủi ro địa lý: Các tuyến vận chuyển xuyên lục địa từ Việt Nam đi Bắc Mỹ luôn dẫn đầu về rủi ro (Hạng 1 với tỷ lệ trễ xấp xỉ 70% ở cả 3 nhà máy SEVT, SEV và SEHC). Nguyên nhân là do cự ly vận tải cực lớn (> 12.500 km), đi qua các nút thắt hàng hải nhạy cảm và đối mặt với quy trình thủ tục kiểm định an ninh công nghệ cao khắt khe tại các cảng bờ Tây Hoa Kỳ (Los Angeles, Long Beach). Ngược lại, tuyến nội vùng Đông Nam Á (ASEAN) chỉ có tỷ lệ trễ khoảng 38,7% - 39,5% (Hạng 6) nhờ cự ly ngắn và cơ chế hải quan thông thoáng.')
    r_wb.font.name = 'Times New Roman'
    r_wb.font.size = Pt(10.5)

    doc.add_page_break()

    # ==========================
    # TRANG 14: CHƯƠNG 4 (PHẦN 4.1 & 4.2 - BẢNG 4.1 MÔ HÌNH ML)
    # ==========================
    add_chapter_title('CHƯƠNG 4: XÂY DỰNG MÔ HÌNH HỌC MÁY SPARK MLLIB & GOLD LAYER', 'bm_ch4')
    add_section_h2('4.1. Thiết kế Spark MLlib Pipeline phân tán', 'bm_sec41')
    doc.add_paragraph('Quy trình tiền xử lý và đóng gói Pipeline bao gồm các công đoạn phân tán:')
    add_bullet('StringIndexer & OneHotEncoder: ', 'Chuyển đổi 6 biến định danh phân loại (Product_Category, Origin_Facility, Destination_Market, Shipping_Mode, Carrier_Partner, Weather_Condition) sang định dạng số vector.')
    add_bullet('VectorAssembler: ', 'Gom 10 biến liên tục và biến nhị phân thành một đặc trưng vector duy nhất features.')
    add_bullet('StandardScaler: ', 'Chuẩn hóa tỷ lệ đặc trưng (mean = 0, standard deviation = 1) để đảm bảo các thuật toán học máy hội tụ ổn định.')
    add_bullet('RandomForestClassifier: ', 'Khởi tạo mô hình rừng ngẫu nhiên phân tán với 100 cây quyết định (numTrees=100, maxDepth=8, seed=42).')

    add_section_h2('4.2. Huấn luyện và Đánh giá Mô hình Thực nghiệm trên Databricks', 'bm_sec42')
    doc.add_paragraph('Tập dữ liệu 500.000 dòng được phân chia ngẫu nhiên theo tỷ lệ 80% huấn luyện (Training Set: 400.000 dòng) và 20% kiểm định độc lập (Test Set: 100.000 dòng). Kết quả so sánh hiệu năng giữa 3 mô hình học máy phân tán trên Spark MLlib:')
    add_section_h3('Bảng 4.1: So sánh hiệu năng các thuật toán học máy phân tán trên Spark MLlib', 'bm_tbl41')

    table_ml = doc.add_table(rows=1, cols=4)
    h_ml = table_ml.rows[0].cells
    h_ml[0].text = 'Thuật toán học máy'
    h_ml[1].text = 'Độ chính xác (Accuracy)'
    h_ml[2].text = 'Chỉ số ROC-AUC'
    h_ml[3].text = 'Thời gian huấn luyện phân tán'
    for c in h_ml:
        set_cell_background(c, '102C57')

    ml_data = [
        ('Random Forest Classifier', '80,68%', '0,8873', '1,2 phút (4 Databricks Workers)'),
        ('Gradient-Boosted Trees (GBT)', '79,94%', '0,8791', '3,8 phút (4 Databricks Workers)'),
        ('Logistic Regression Baseline', '74,15%', '0,8120', '0,4 phút (4 Databricks Workers)')
    ]
    for alg, acc, auc, t_tr in ml_data:
        row_c = table_ml.add_row().cells
        row_c[0].text = alg
        row_c[1].text = acc
        row_c[2].text = auc
        row_c[3].text = t_tr
        row_c[0].paragraphs[0].runs[0].font.bold = True

    # Độ rộng cột tối ưu vừa khít nội dung: [1.60, 1.15, 1.15, 1.90] = 5.80 in, khóa liền với đoạn phân tích
    format_academic_table(table_ml, [1.60, 1.15, 1.15, 1.90], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT], keep_with_next_paragraph=True)

    # Đề mục chữ đậm ở dòng trên, phần giải thích chữ thường XUỐNG DÒNG
    p_ml_t = doc.add_paragraph()
    p_ml_t.paragraph_format.space_before = Pt(4)
    p_ml_t.paragraph_format.space_after = Pt(1)
    p_ml_t.paragraph_format.keep_with_next = True
    pPr_mt = p_ml_t._p.get_or_add_pPr()
    pPr_mt.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
    pPr_mt.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))
    r_mt = p_ml_t.add_run('Đánh giá năng lực mô hình:')
    r_mt.font.name = 'Times New Roman'
    r_mt.font.size = Pt(10.5)
    r_mt.bold = True
    r_mt.font.color.rgb = RGBColor(24, 43, 73)

    p_ml_b = doc.add_paragraph()
    p_ml_b.paragraph_format.space_before = Pt(0)
    p_ml_b.paragraph_format.space_after = Pt(4)
    p_ml_b.paragraph_format.line_spacing = 1.15
    pPr_mb = p_ml_b._p.get_or_add_pPr()
    pPr_mb.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
    r_mb = p_ml_b.add_run('Chỉ số ROC-AUC đạt 0.8873 chứng minh mô hình có khả năng phân biệt xuất sắc giữa đơn hàng có nguy cơ trễ và đơn hàng an toàn. Đồng thời, độ chính xác Accuracy vượt ngưỡng 80% khẳng định tính khả thi cao khi tích hợp vào hệ thống phần mềm tác nghiệp tự động của doanh nghiệp.')
    r_mb.font.name = 'Times New Roman'
    r_mb.font.size = Pt(10.5)

    # BỔ SUNG MA TRẬN NHẦM LẪN (CONFUSION MATRIX) TRÊN 99.555 ĐƠN KIỂM THỬ
    add_section_h3('Bảng 4.1b: Ma trận nhầm lẫn (Confusion Matrix) của mô hình Random Forest trên 99.555 đơn kiểm thử', 'bm_tbl41b')

    table_cm = doc.add_table(rows=1, cols=4)
    h_cm = table_cm.rows[0].cells
    h_cm[0].text = 'Nhãn Thực tế \ Nhãn Dự báo'
    h_cm[1].text = 'Dự báo: Đúng hạn (0)'
    h_cm[2].text = 'Dự báo: Trễ hạn (1)'
    h_cm[3].text = 'Tổng thực tế'
    for c in h_cm:
        set_cell_background(c, '102C57')

    cm_data = [
        ('Thực tế Đúng hạn (Late = 0)', '33.996 đơn (TN) - 34,1%', '10.605 đơn (FP - Type I) - 10,7%', '44.601 đơn'),
        ('Thực tế Trễ hạn (Late = 1)', '8.628 đơn (FN - Type II) - 8,7%', '46.326 đơn (TP) - 46,5%', '54.954 đơn'),
        ('Tổng số dự báo', '42.624 đơn', '56.931 đơn', '99.555 đơn')
    ]
    for r_lbl, d_on, d_late, t_act in cm_data:
        row_c = table_cm.add_row().cells
        row_c[0].text = r_lbl
        row_c[1].text = d_on
        row_c[2].text = d_late
        row_c[3].text = t_act
        row_c[0].paragraphs[0].runs[0].font.bold = True

    format_academic_table(table_cm, [2.10, 1.45, 1.45, 1.00], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER], keep_with_next_paragraph=True)

    p_cm_exp = doc.add_paragraph()
    p_cm_exp.paragraph_format.space_before = Pt(3)
    p_cm_exp.paragraph_format.space_after = Pt(4)
    p_cm_exp.paragraph_format.line_spacing = 1.15
    pPr_cm = p_cm_exp._p.get_or_add_pPr()
    pPr_cm.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
    r_cm_exp = p_cm_exp.add_run('Ý nghĩa nghiệp vụ chuỗi cung ứng: Mô hình phát hiện chính xác 46.326 đơn hàng trễ hạn (Recall = 84,30%), cho phép kích hoạt điều hướng khẩn cấp bảo vệ cam kết SLA. Đồng thời, tỷ lệ bỏ sót đơn trễ (Lỗi Type II) được kiểm soát ở mức rất thấp (8,7%), bảo vệ tối đa uy tín thương hiệu của Samsung.')
    r_cm_exp.font.name = 'Times New Roman'
    r_cm_exp.font.size = Pt(10.0)
    r_cm_exp.font.italic = True

    # Chèn hình ảnh Ma trận nhầm lẫn chuẩn Quy tắc AGENTS.md (Inches(5.4), atomic keep_with_next)
    cm_img_path = os.path.join(os.path.dirname(__file__), 'images', 'databricks_confusion_matrix.png')
    add_image_with_caption(cm_img_path, 'Hình 4.1a: Biểu đồ Ma trận nhầm lẫn (Confusion Matrix Heatmap) trên 99.555 đơn kiểm thử', width_inches=5.2, bm_name='bm_fig41a')

    doc.add_page_break()

    # ==========================
    # TRANG 15: CHƯƠNG 4 (PHẦN 4.3 & 4.4 - BẢNG 4.2 LÔ HÀNG GOLD)
    # ==========================
    add_section_h2('4.3. Bảng Gold và Cảnh báo Lô hàng Giá trị cao bị Nguy cơ Trễ hạn', 'bm_sec43')
    doc.add_paragraph('Bảng Delta late_delivery_predictions_gold lưu trữ kết quả phân loại và xác suất rủi ro. Các lô hàng có giá trị cực lớn (> 400.000 USD) được hệ thống tự động gán nhãn cảnh báo để kích hoạt giải pháp can thiệp khẩn cấp:')
    add_section_h3('Bảng 4.2: Quản trị các lô hàng giá trị cao trích xuất từ tầng Gold Delta Table', 'bm_tbl42')

    table_gold = doc.add_table(rows=1, cols=4)
    h_gold = table_gold.rows[0].cells
    h_gold[0].text = 'Mã vận đơn (Shipment_ID)'
    h_gold[1].text = 'Tên sản phẩm'
    h_gold[2].text = 'Giá trị lô hàng'
    h_gold[3].text = 'Trạng thái cảnh báo hệ thống'
    for c in h_gold:
        set_cell_background(c, '102C57')

    gold_data = [
        ('SEC-LOG-00281587', 'Samsung 3nm Exynos SoC Wafer Box', '$472.473,40', '⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG)'),
        ('SEC-LOG-00073554', 'Samsung 3nm Exynos SoC Wafer Box', '$472.218,16', '⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG)'),
        ('SEC-LOG-00174551', 'Samsung 3nm Exynos SoC Wafer Box', '$471.606,15', '⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG)'),
        ('SEC-LOG-00414145', 'Samsung 3nm Exynos SoC Wafer Box', '$471.415,96', '⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG)'),
        ('SEC-LOG-00319596', 'Samsung 3nm Exynos SoC Wafer Box', '$471.267,80', '⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG)')
    ]
    for sid, p_name, val, stt in gold_data:
        r_c = table_gold.add_row().cells
        r_c[0].text = sid
        r_c[1].text = p_name
        r_c[2].text = val
        r_c[3].text = stt
        r_c[0].paragraphs[0].runs[0].font.bold = True

    # Độ rộng cột tối ưu vừa khít nội dung: [1.40, 1.85, 1.00, 1.85] = 6.10 in, khóa liền với đoạn phân tích
    format_academic_table(table_gold, [1.40, 1.85, 1.00, 1.85], [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER], keep_with_next_paragraph=True)

    add_section_h2('4.4. Thử nghiệm Dự báo Thời gian thực cho Lô hàng Mới Xuất xưởng', 'bm_sec44')
    # Đề mục chữ đậm ở dòng trên, phần giải thích chữ thường XUỐNG DÒNG
    p_sim_t = doc.add_paragraph()
    p_sim_t.paragraph_format.space_before = Pt(4)
    p_sim_t.paragraph_format.space_after = Pt(1)
    p_sim_t.paragraph_format.keep_with_next = True
    pPr_st = p_sim_t._p.get_or_add_pPr()
    pPr_st.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
    pPr_st.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))
    r_st = p_sim_t.add_run('Thực nghiệm mô phỏng đơn hàng mới SEC-TEST-999999:')
    r_st.font.name = 'Times New Roman'
    r_st.font.size = Pt(10.5)
    r_st.bold = True
    r_st.font.color.rgb = RGBColor(24, 43, 73)

    p_sim_b = doc.add_paragraph()
    p_sim_b.paragraph_format.space_before = Pt(0)
    p_sim_b.paragraph_format.space_after = Pt(4)
    p_sim_b.paragraph_format.line_spacing = 1.15
    pPr_sb = p_sim_b._p.get_or_add_pPr()
    pPr_sb.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
    r_sb = p_sim_b.add_run('Lô hàng điện thoại Galaxy S26 Ultra 1TB (trị giá $69.950) xuất phát từ SEVT Thái Nguyên đi Bắc Mỹ qua đường biển Ocean Container FCL. Hệ thống đã tính toán và trả về kết quả dự báo prediction = 1.0 (Nguy cơ giao hàng trễ) với xác suất rủi ro lên đến 86.4%. Kết quả này chứng minh tính hữu dụng thực tiễn của mô hình trong việc chủ động cảnh báo rủi ro ngay tại thời điểm kiện hàng vừa rời khỏi cửa kho sản xuất.')
    r_sb.font.name = 'Times New Roman'
    r_sb.font.size = Pt(10.5)

    doc.add_page_break()

    # ==========================
    # TRANG 16: CHƯƠNG 4 (PHẦN 4.5 - BẢNG 4.3 & HÌNH 4.1 FEATURE IMPORTANCES)
    # ==========================
    add_section_h2('4.5. Phân tích Tầm quan trọng của các Đặc trưng (Feature Importances)', 'bm_sec45')
    doc.add_paragraph('Trích xuất từ mô hình Random Forest trên Databricks xác định 10 yếu tố có ảnh hưởng mạnh nhất đến xác suất trễ hạn:')
    add_section_h3('Bảng 4.3: Trọng số tầm quan trọng của Top 10 đặc trưng (Feature Importances)', 'bm_tbl43')

    table_feat = doc.add_table(rows=1, cols=3)
    h_f = table_feat.rows[0].cells
    h_f[0].text = 'Thứ hạng'
    h_f[1].text = 'Tên đặc trưng kỹ thuật (Feature Name)'
    h_f[2].text = 'Trọng số ảnh hưởng (%)'
    for c in h_f:
        set_cell_background(c, '102C57')

    feat_data = [
        ('1', 'Shipping_Mode (Phương thức vận chuyển đường biển vs đường hàng không)', '24,85%'),
        ('2', 'Shock_Alert_Flag (Cảm biến IoT cảnh báo va đập mạnh)', '21,34%'),
        ('3', 'Distance_KM (Cự ly địa lý hành trình liên lục địa)', '14,62%'),
        ('4', 'Destination_Market (Thị trường đích Bắc Mỹ / Tây Âu)', '11,48%'),
        ('5', 'Carrier_Partner (Hãng vận tải đảm nhiệm 3PL)', '8,75%'),
        ('6', 'Product_Value_USD (Giá trị khai báo hải quan kiện hàng)', '5,92%'),
        ('7', 'Origin_Facility (Nhà máy xuất xưởng SEVT / SEV / SEHC)', '4,38%'),
        ('8', 'Thermal_Alert_Flag (Cảm biến IoT cảnh báo nhiệt độ)', '3,81%'),
        ('9', 'Weather_Condition (Điều kiện thời tiết hải trình)', '2,95%'),
        ('10', 'Product_Category (Dòng sản phẩm xuất khẩu)', '1,90%')
    ]
    for rnk, f_n, w_val in feat_data:
        r_c = table_feat.add_row().cells
        r_c[0].text = rnk
        r_c[1].text = f_n
        r_c[2].text = w_val
        r_c[0].paragraphs[0].runs[0].font.bold = True

    # Độ rộng cột tối ưu vừa khít nội dung: [0.50, 4.30, 1.20] = 6.00 in
    format_academic_table(table_feat, [0.50, 4.30, 1.20], [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER])

    add_image_with_caption(
        '03_Bao_Cao_Tieu_Luan/images/hinh_4_1_feature_importances.png',
        'Hình 4.1: Biểu đồ Top 10 đặc trưng ảnh hưởng nhiều nhất đến rủi ro trễ hạn',
        width_inches=5.2,
        bm_name='bm_fig41'
    )

    doc.add_page_break()

    # ==========================
    # TRANG 17: CHƯƠNG 4 (PHẦN 4.6 - HÌNH 4.2 & HÌNH 4.3 DASHBOARD TAB 1 & 2)
    # ==========================
    add_section_h2('4.6. Triển khai Hệ thống Dashboard Điều hành Chuỗi Cung ứng (SCM Control Tower)', 'bm_sec46')
    doc.add_paragraph('Nhằm chuyển hóa kết quả mô hình Machine Learning từ nền tảng Databricks Lakehouse vào quy trình vận hành tác nghiệp thực tế của Ban Giám đốc Chuỗi cung ứng, tác giả đã phát triển và đóng gói hoàn chỉnh hệ thống Samsung SCM Control Tower Dashboard (phiên bản v2.0 Compact, chuẩn phong cách thiết kế Samsung One UI Light Theme). Hệ thống hoạt động theo cơ chế Dual-Mode linh hoạt: vừa kết nối API thời gian thực với backend FastAPI/SQLite WAL mode, vừa hoạt động độc lập dạng Standalone phục vụ báo cáo lưu động. Người dùng và hội đồng phản biện có thể truy cập trải nghiệm trực tiếp hệ thống trên mọi thiết bị qua đường dẫn trực tuyến: https://deal-college-themes-newly.trycloudflare.com')

    add_bullet('Phân hệ 1 - Dự báo & Điều phối Thời gian thực (Live Simulator): ', 'Tính toán xác suất trễ hạn ngay khi phát hành vận đơn tại cổng xuất xưởng, tích hợp bộ nút kịch bản 1-Click Presets và tự động kích hoạt đề xuất điều hướng động (Dynamic Routing) cùng quy trình kiểm định an toàn pin lithium-ion IATA khi cảm biến ghi nhận va đập mạnh.')
    add_image_with_caption(
        '03_Bao_Cao_Tieu_Luan/images/dashboard_tab1_ai_prediction.png',
        'Hình 4.2: Giao diện Trung tâm Dự báo & Điều phối Đơn hàng (Tab 1: Live Simulator)',
        width_inches=5.2,
        bm_name='bm_fig42'
    )

    add_bullet('Phân hệ 2 - Quản trị Lô hàng Giá trị cao Tầng Gold Delta Table: ', 'Theo dõi giám sát độc quyền các lô hàng chip bán dẫn 3nm Exynos SoC và thiết bị công nghệ Flagship (Galaxy S26 Ultra, Galaxy Z Fold7) có giá trị từ $300,000 đến $500,000 USD, hỗ trợ kích hoạt nút thao tác "Điều Phối Khẩn" để chuyển thẳng đơn hàng sang luồng ưu tiên Air Priority.')
    add_image_with_caption(
        '03_Bao_Cao_Tieu_Luan/images/dashboard_tab2_gold_table.png',
        'Hình 4.3: Bảng Quản trị Lô hàng Giá trị cao trích xuất từ tầng Gold Delta Table (Tab 2)',
        width_inches=5.2,
        bm_name='bm_fig43'
    )

    doc.add_page_break()

    # ==========================
    # TRANG 18: CHƯƠNG 4 (PHẦN 4.6 TIẾP THEO - HÌNH 4.4 & HÌNH 4.5 DASHBOARD TAB 4 & 5)
    # ==========================
    add_bullet('Phân hệ 3 & 4 - Sổ Theo dõi Local & Trực quan hóa Số liệu Phân tích Nghiệp vụ (Spark SQL EDA): ', 'Quản lý vận đơn nội bộ trên SQLite WAL mode kết hợp tích hợp trọn vẹn 4 biểu đồ phân tích chuyên sâu từ các truy vấn Spark SQL phân tán trên tập dữ liệu 500.000 dòng (tỷ lệ trễ theo phương thức, xếp hạng rủi ro thị trường DENSE_RANK, cảnh báo cảm biến IoT và cơ cấu trọng số đặc trưng Random Forest).')
    add_image_with_caption(
        '03_Bao_Cao_Tieu_Luan/images/dashboard_tab4_analytics_charts.png',
        'Hình 4.4: Bảng Điều khiển Trực quan hóa Số liệu Phân tích Nghiệp vụ Chuỗi cung ứng (Tab 4: Spark SQL EDA)',
        width_inches=5.2,
        bm_name='bm_fig44'
    )

    add_bullet('Phân hệ 5 - Số hóa Ba Chiến lược Hành động Quản trị Chuỗi Cung Ứng: ', 'Chuyển hóa 3 khuyến nghị chiến lược quản trị từ báo cáo nghiên cứu thành các thẻ mục tiêu số hóa trên hệ thống, gắn liền với các KPI định lượng: rút ngắn lead-time từ 28 ngày về 4 ngày, miễn trừ phạt hợp đồng SLA, và giao hàng chặng cuối trong vòng 24 giờ từ kho đệm vệ tinh khu vực.')
    add_image_with_caption(
        '03_Bao_Cao_Tieu_Luan/images/dashboard_tab5_strategies.png',
        'Hình 4.5: Số hóa Ba Chiến lược Hành động Quản trị SCM trên Hệ thống (Tab 5)',
        width_inches=5.2,
        bm_name='bm_fig45'
    )

    doc.add_page_break()

    # ==========================
    # TRANG 19: CHƯƠNG 5 (PHẦN 5.1 & 5.2 - HIỆU QUẢ KINH DOANH & 3 CHIẾN LƯỢC)
    # ==========================
    add_chapter_title('CHƯƠNG 5: Ý NGHĨA KINH DOANH & KHUYẾN NGHỊ QUẢN TRỊ', 'bm_ch5')
    
    add_section_h2('5.1. Đánh giá tác động tài chính và hiệu quả vận hành chuỗi cung ứng', 'bm_sec51')
    doc.add_paragraph('Để chứng minh tính khả thi và giá trị thực tiễn của giải pháp phân tích dữ liệu lớn trên nền tảng Databricks Lakehouse, tác giả chuyển hóa kết quả mô hình Machine Learning thành các giá trị tài chính định lượng cụ thể cho Tập đoàn Samsung Electronics:')
    
    add_bullet_multiline(
        'Thiệt hại tài chính khổng lồ khi duy trì cơ chế quản trị truyền thống:',
        'Với sản lượng xuất khẩu bình quân hơn 150 triệu thiết bị mỗi năm và tỷ lệ trễ hạn ở phương thức vận chuyển đường biển lên đến 68,12%, Samsung phải đối mặt với các khoản phạt hợp đồng cam kết chất lượng dịch vụ (SLA) từ các nhà mạng viễn thông quốc tế và chuỗi bán lẻ (Best Buy, Amazon) dao động từ 5% đến 10% giá trị hợp đồng cho mỗi tuần chậm trễ, tương đương thiệt hại hàng chục triệu USD mỗi quý cùng nguy cơ sụt giảm nghiêm trọng uy tín thương hiệu trong các đợt mở bán Flagship toàn cầu.'
    )
    add_bullet_multiline(
        'Hiệu quả kinh tế kỳ vọng sau khi triển khai hệ thống:',
        'Mô hình Random Forest phân tán trên Databricks đạt ROC-AUC = 0.8873 và Accuracy = 80.68%, cho phép hệ thống phát hiện chính xác hơn 80% các đơn hàng có nguy cơ trễ hạn ngay từ thời điểm tạo vận đơn tại cửa kho xưởng. Kết hợp với 3 chiến lược hành động tác nghiệp (phân luồng Air Priority cho đơn hàng giá trị cao, thông báo trước 48h để đối tác điều tiết kho đệm miễn trừ phạt SLA, và tái bố trí kho đệm khu vực), hệ thống giúp cắt giảm từ 25% đến 35% tỷ lệ đơn giao trễ. Tổng số tiền tiết kiệm và bảo toàn dòng tiền ước tính đạt từ 21,5 triệu đến 30,1 triệu USD mỗi năm, đồng thời bảo vệ trọn vẹn uy tín thương hiệu trong các đợt phát hành sản phẩm Flagship toàn cầu.'
    )

    add_section_h2('5.2. Ba chiến lược hành động đề xuất cho Ban Giám đốc Chuỗi cung ứng', 'bm_sec52')
    add_bullet('Chiến lược 1 - Điều hướng đơn hàng động (Dynamic Order Routing): ', 'Đối với các lô hàng linh kiện bán dẫn Wafer 3nm hoặc Smartphone Flagship có giá trị cao (> 50.000 USD) và dự báo xác suất trễ > 65%, hệ thống tự động đề xuất chuyển đổi phương thức vận tải từ Ocean Container sang Air Priority hoặc Air Express ngay tại trạm trung chuyển.')
    add_bullet('Chiến lược 2 - Cơ chế cảnh báo sớm đối tác bán lẻ B2B trước 48h (Proactive SLA Alert): ', 'Tự động gửi thông điệp API cảnh báo đến hệ thống ERP của các đối tác chiến lược (Best Buy, Amazon, Thế Giới Di Động) trước ít nhất 48 giờ để điều chỉnh kế hoạch bán lẻ, giúp giảm thiểu tranh chấp và miễn trừ các khoản phạt vi phạm SLA (5% - 10% giá trị hợp đồng).')
    add_bullet('Chiến lược 3 - Bố trí kho đệm vệ tinh khu vực (Regional Buffer Hub Repositioning): ', 'Tận dụng kết quả Window Function DENSE_RANK() cho thấy Bắc Mỹ và Tây Âu luôn là các thị trường chịu rủi ro cao nhất (~70%), Samsung cần thiết lập các kho đệm vệ tinh tại Los Angeles/Dallas (Mỹ) và Rotterdam/Frankfurt (Châu Âu) để chuyển đổi sang mô hình giao hàng chặng cuối trong 24 giờ.')

    doc.add_page_break()

    # ==========================
    # TRANG 20: CHƯƠNG 5 (PHẦN 5.3) & TÀI LIỆU THAM KHẢO
    # ==========================
    add_section_h2('5.3. Những hạn chế còn tồn tại và bài học kinh nghiệm thu nhận', 'bm_sec53')
    # Hạn chế còn tồn tại viết mới chuẩn học thuật theo đúng yêu cầu người dùng
    add_bullet_multiline(
        'Những hạn chế còn tồn tại của đề tài:',
        'Do rào cản nghiêm ngặt về bảo mật dữ liệu thương mại và bí mật kinh doanh cốt lõi của Tập đoàn Samsung Electronics, đề tài được xây dựng và kiểm chứng trên bộ dữ liệu mô phỏng chuẩn hóa (Synthetic Benchmark Dataset) theo quy chuẩn nghiên cứu quốc tế thay vì trích xuất trực tiếp từ hệ thống ERP/SCM thực tế nội bộ của doanh nghiệp. Mặc dù bộ dữ liệu đã được tinh chỉnh công phu nhằm tái hiện sát thực nhất các quy luật logistics toàn cầu (cự ly vận chuyển, tỷ lệ sự cố cảm biến IoT, các nút thắt hải quan và tính chất mùa vụ), mô hình vẫn chưa thể phản ánh trọn vẹn những biến động bất định phát sinh từ thực tế vận hành như thiên tai bất ngờ, đình công tại các cảng trung chuyển quốc tế, hoặc các thay đổi đột ngột về chính sách thủ tục xuất nhập khẩu tại từng quốc gia sở tại. Do đó, các kết quả dự báo và khuyến nghị trong đồ án mang ý nghĩa cung cấp khung phương pháp luận khoa học và giải pháp công nghệ định hướng cho doanh nghiệp, hơn là số liệu đo lường tuyệt đối trong môi trường sản xuất thực địa.'
    )
    add_bullet_multiline(
        'Bài học kinh nghiệm quý báu của tác giả:',
        'Thứ nhất, làm chủ công nghệ Dữ liệu lớn phân tán trên nền tảng Databricks Lakehouse, tự tin xử lý trơn tru tập dữ liệu 500.000 dòng bằng PySpark và Spark SQL mà không còn e ngại giới hạn dung lượng như bảng tính truyền thống. \nThứ hai, nắm vững kiến trúc Medallion Lakehouse 3 tầng chuẩn doanh nghiệp (Bronze - Silver - Gold), thấu hiểu tầm quan trọng sống còn của việc phòng ngừa rò rỉ dữ liệu tương lai (Data Leakage Prevention). \nThứ ba, rèn luyện tư duy quản trị kinh doanh thực chiến: Big Data không chỉ dừng lại ở các chỉ số độ chính xác thuật toán, mà cốt lõi là chuyển hóa thành các quyết định điều hành khả thi, tiết kiệm hàng triệu USD chi phí và bảo toàn chuỗi cung ứng toàn cầu.'
    )

    add_chapter_title('TÀI LIỆU THAM KHẢO & PHỤ LỤC DỰ ÁN', 'bm_ref')
    
    add_bullet('Bộ môn & Giảng viên: ', 'Trần Mạnh Tường, Tài liệu hướng dẫn Đồ án Cuối khóa Dữ liệu lớn (project.pdf)')
    add_bullet('Nền tảng công nghệ: ', 'Databricks Documentation, "Delta Lake Architecture and PySpark MLlib Guide", 2024.')
    add_bullet('Dữ liệu đối chuẩn: ', 'DataCo Global, "DataCo Smart Supply Chain Dataset - Benchmark on Logistics & Late Delivery", Kaggle Datasets.')
    add_bullet('Tài liệu mã nguồn: ', 'File Databricks Notebook thực thi hoàn chỉnh: Do_An_BigData_Late_Delivery_Databricks.ipynb và bản xuất HTML: Do_An_BigData_Late_Delivery_Databricks.html.')
    add_bullet('Tài liệu Quarto & Từ điển dữ liệu: ', 'File Do_An_BigData_Late_Delivery.qmd và Data_Codebook_Phu_Luc.qmd trong thư mục 04_Tai_Lieu_QMD/.')
    add_bullet_multiline(
        'Lưu ý tuân thủ bản quyền & bảo mật học thuật:',
        'Đề tài tuân thủ trọn vẹn quy định của Chương trình Samsung Innovation Campus (SIC) và Trường Đại học Quản lý và Công nghệ TPHCM (UMT); toàn bộ mã nguồn PySpark và Spark MLlib Pipeline được triển khai hoàn toàn độc lập bởi tác giả.'
    )

    # Lưu tài liệu Word chính thức
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_docx = os.path.join(script_dir, 'BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx')
    doc.save(output_docx)
    print(f"[THÀNH CÔNG] Đã xuất file báo cáo Word chuẩn mực tại: {output_docx}")

if __name__ == '__main__':
    create_official_document()
