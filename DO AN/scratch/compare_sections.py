import docx
import sys
import re

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx")

# Extract all text and paragraphs from P174 to P230 in docx
docx_paras = []
for idx in range(174, 231):
    p = doc.paragraphs[idx]
    docx_paras.append((idx, p.text, len(p._p.xpath('.//a:blip')) > 0))

print(f"Total paragraphs in docx range: {len(docx_paras)}")

with open(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md", "r", encoding="utf-8") as f:
    md_text = f.read()

# Find section 4.6 and 5.1, 5.2 in md
pos_46 = md_text.find("4.6.")
pos_53 = md_text.find("5.3.")
md_sec = md_text[pos_46:pos_53] if pos_46 != -1 and pos_53 != -1 else ""

with open(r"d:\Ai\BD2\DO AN\scratch\compare_docx_md.txt", "w", encoding="utf-8") as out:
    out.write("=== DOCX PARAS 174..230 ===\n")
    for idx, t, has_img in docx_paras:
        if t.strip() or has_img:
            out.write(f"[{idx}] (img={has_img}): {repr(t)}\n")
        else:
            out.write(f"[{idx}] (EMPTY)\n")
            
    out.write("\n\n=== MD SECTION 4.6 to 5.2 ===\n")
    out.write(md_sec)

print("Comparison written to scratch/compare_docx_md.txt")
