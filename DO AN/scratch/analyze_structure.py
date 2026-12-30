import docx
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx")

with open(r"d:\Ai\BD2\DO AN\scratch\analyze_docx_structure.txt", "w", encoding="utf-8") as out:
    for idx, p in enumerate(doc.paragraphs):
        has_img = len(p._p.xpath('.//a:blip')) > 0
        has_pb = 'w:br w:type="page"' in p._p.xml
        
        # We only care about paragraphs from idx 165 onwards
        if idx >= 165:
            text_preview = p.text.strip()
            out.write(f"P[{idx}] | img={has_img} | pb={has_pb} | style={p.style.name} | len={len(p.text)}\n")
            if text_preview:
                out.write(f"   TEXT: {text_preview}\n")
            elif has_img:
                out.write(f"   [IMAGE PARAGRAPH]\n")
            else:
                out.write(f"   [EMPTY PARAGRAPH / NEWLINE]\n")

print("Written to scratch/analyze_docx_structure.txt")
