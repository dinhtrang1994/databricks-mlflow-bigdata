import docx
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx")

with open(r"d:\Ai\BD2\DO AN\scratch\p17_18_19_details.txt", "w", encoding="utf-8") as f:
    for idx in range(174, 226):
        p = doc.paragraphs[idx]
        f.write(f"--- P[{idx}] (style={p.style.name}, align={p.alignment}, sb={p.paragraph_format.space_before}, sa={p.paragraph_format.space_after}, ls={p.paragraph_format.line_spacing}) ---\n")
        f.write(f"TEXT: {p.text}\n")
        for r_idx, r in enumerate(p.runs):
            f.write(f"  Run[{r_idx}]: text={repr(r.text)}, bold={r.bold}, italic={r.italic}, font={r.font.name}, sz={r.font.size}\n")
        f.write("\n")

print("Saved details to scratch/p17_18_19_details.txt")
