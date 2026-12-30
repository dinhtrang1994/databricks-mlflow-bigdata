import docx
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx")

# Let's inspect paragraphs 174 to 226
print("=== DETAILED DOCX PARAGRAPHS 174 TO 226 ===")
for i in range(174, 226):
    p = doc.paragraphs[i]
    runs = p.runs
    has_img = len(p._p.xpath('.//a:blip')) > 0
    t = p.text
    if t.strip() or has_img:
        print(f"P[{i}] style={p.style.name} len={len(t)} img={has_img}")
        print(f"    text: {repr(t)}")
        for r_i, r in enumerate(runs):
            if r.text:
                print(f"      run[{r_i}] (b={r.bold}, i={r.italic}): {repr(r.text)}")
    else:
        print(f"P[{i}] EMPTY")
