import os
import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()

def add_bookmark(p, bookmark_id, bookmark_name):
    bm_start = parse_xml(f'<w:bookmarkStart {nsdecls("w")} w:id="{bookmark_id}" w:name="{bookmark_name}"/>')
    bm_end = parse_xml(f'<w:bookmarkEnd {nsdecls("w")} w:id="{bookmark_id}"/>')
    p._p.insert(0, bm_start)
    p._p.append(bm_end)

def add_hyperlink_p(doc, anchor_name, text, page_num, lvl=1):
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pPr.append(parse_xml(
        f'<w:tabs {nsdecls("w")}>\n'
        f'  <w:tab {nsdecls("w")} w:val="right" w:leader="dot" w:pos="9072"/>\n'
        f'</w:tabs>'
    ))
    b_val = "1" if lvl == 1 else "0"
    color_val = "102C57" if lvl == 1 else "282828"
    hl = parse_xml(
        f'<w:hyperlink {nsdecls("w")} w:anchor="{anchor_name}" w:history="1">\n'
        f'  <w:r>\n'
        f'    <w:rPr>\n'
        f'      <w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>\n'
        f'      <w:sz {nsdecls("w")} w:val="20"/>\n'
        f'      <w:b {nsdecls("w")} w:val="{b_val}"/>\n'
        f'      <w:color {nsdecls("w")} w:val="{color_val}"/>\n'
        f'    </w:rPr>\n'
        f'    <w:t {nsdecls("w")}>{text}</w:t>\n'
        f'  </w:r>\n'
        f'  <w:r>\n'
        f'    <w:tab {nsdecls("w")}/>\n'
        f'  </w:r>\n'
        f'  <w:r>\n'
        f'    <w:rPr>\n'
        f'      <w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>\n'
        f'      <w:sz {nsdecls("w")} w:val="20"/>\n'
        f'      <w:b {nsdecls("w")} w:val="1"/>\n'
        f'      <w:color {nsdecls("w")} w:val="102C57"/>\n'
        f'    </w:rPr>\n'
        f'    <w:t {nsdecls("w")}>{page_num}</w:t>\n'
        f'  </w:r>\n'
        f'</w:hyperlink>'
    )
    p._p.append(hl)
    return p

target_p = doc.add_paragraph('Destination Heading')
add_bookmark(target_p, '1', 'sec_ch1')
add_hyperlink_p(doc, 'sec_ch1', 'CHƯƠNG 1', 6, 1)

os.makedirs('scratch', exist_ok=True)
doc.save('scratch/test_bookmark.docx')
print('Bookmark & Hyperlink test succeeded!')
