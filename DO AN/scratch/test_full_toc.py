import os
import html
import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document()
bookmark_counter = 0

def add_bookmark_to_p(p, bm_name):
    global bookmark_counter
    bookmark_counter += 1
    bm_id = str(bookmark_counter)
    bm_start = parse_xml(f'<w:bookmarkStart {nsdecls("w")} w:id="{bm_id}" w:name="{bm_name}"/>')
    bm_end = parse_xml(f'<w:bookmarkEnd {nsdecls("w")} w:id="{bm_id}"/>')
    p._p.insert(0, bm_start)
    p._p.append(bm_end)

def add_toc_item_linked(doc, title, pg, lvl, bm_name):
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
    color_val = "102C57" if lvl == 1 else "323232"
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

# Create TOC items
add_toc_item_linked(doc, 'CHƯƠNG 1: TÍNH CẤP THIẾT CỦA ĐỀ TÀI & BÀI TOÁN KINH DOANH', 6, 1, 'bm_ch1')
add_toc_item_linked(doc, '1.1. Bối cảnh chuỗi cung ứng thiết bị điện tử toàn cầu của Samsung Electronics', 6, 2, 'bm_sec11')

doc.add_page_break()

# Target Chapter 1
p_ch1 = doc.add_paragraph('CHƯƠNG 1: TÍNH CẤP THIẾT CỦA ĐỀ TÀI & BÀI TOÁN KINH DOANH')
add_bookmark_to_p(p_ch1, 'bm_ch1')

p_sec11 = doc.add_paragraph('1.1. Bối cảnh chuỗi cung ứng thiết bị điện tử toàn cầu của Samsung Electronics')
add_bookmark_to_p(p_sec11, 'bm_sec11')

os.makedirs('scratch', exist_ok=True)
doc.save('scratch/test_full_toc.docx')
print('test_full_toc.docx saved successfully with html.escape!')
