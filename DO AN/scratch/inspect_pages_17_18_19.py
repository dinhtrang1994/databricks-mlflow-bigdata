import docx
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx")

print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")

# In python-docx, page breaks are often marked by page break elements or paragraphs with 'page_break' or w:br w:type="page"
# Let's count page breaks and inspect paragraphs around page breaks 15, 16, 17, 18, 19
page_num = 1
page_content = {1: []}

for p_idx, p in enumerate(doc.paragraphs):
    # Check if this paragraph contains a page break
    has_break = False
    for r in p.runs:
        if 'lastRenderedPageBreak' in r._r.xml or 'w:br w:type="page"' in r._r.xml:
            has_break = True
    # or check xml directly
    if 'w:br w:type="page"' in p._p.xml:
        has_break = True
        
    page_content[page_num].append((p_idx, p.text))
    if has_break:
        page_num += 1
        page_content[page_num] = []

print(f"Total detected pages by page breaks: {page_num}")
for pg in [16, 17, 18, 19, 20]:
    if pg in page_content:
        print(f"\n=================== PAGE {pg} ({len(page_content[pg])} paragraphs) ===================")
        for p_idx, text in page_content[pg]:
            if text.strip():
                print(f"[{p_idx}] {text[:120]}...")
