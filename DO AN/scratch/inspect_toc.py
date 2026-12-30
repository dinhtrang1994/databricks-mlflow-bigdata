import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

with open('03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

page = 1
findings = []

for idx, line in enumerate(lines, 1):
    if line.strip().startswith('def '):
        continue
    if 'doc.add_page_break()' in line:
        page += 1
        findings.append((page, idx, f'--- PAGE BREAK -> Page {page} ---'))

    m_ch = re.search(r"add_chapter_title\((.*?)\)", line)
    if m_ch:
        findings.append((page, idx, f"add_chapter_title: {m_ch.group(1)}"))
    m_h2 = re.search(r"add_section_h2\((.*?)\)", line)
    if m_h2:
        findings.append((page, idx, f"add_section_h2: {m_h2.group(1)}"))
    m_h3 = re.search(r"add_section_h3\((.*?)\)", line)
    if m_h3:
        findings.append((page, idx, f"add_section_h3: {m_h3.group(1)}"))
    m_img = re.search(r"add_image_with_caption\((.*?)\)", line)
    if m_img:
        findings.append((page, idx, f"add_image: {m_img.group(1)}"))
    m_tbl = re.search(r"bm_tbl\w+", line)
    if m_tbl and 'tables_list' not in line:
        findings.append((page, idx, f"tbl bookmark: {m_tbl.group(0)} in {line.strip()[:60]}"))

print(f"Total pages tracked by doc.add_page_break(): {page}")
for p, idx, txt in findings:
    print(f"P.{p:02d} (L.{idx:04d}): {txt}")
