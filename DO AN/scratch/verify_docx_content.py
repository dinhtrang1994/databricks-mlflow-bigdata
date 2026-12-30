import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document(r"03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx")

print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")

# Check headings and keywords
tre_hen_count = 0
bang_45_count = 0
bang_43_count = 0
mon_hoc_matches = []

for p in doc.paragraphs:
    txt = p.text
    if 'trễ hẹn' in txt:
        tre_hen_count += 1
    if 'Bảng 4.5' in txt:
        bang_45_count += 1
    if 'Bảng 4.3' in txt:
        bang_43_count += 1
    if 'môn học' in txt.lower():
        mon_hoc_matches.append(txt.strip())

for tbl in doc.tables:
    for row in tbl.rows:
        for cell in row.cells:
            txt = cell.text
            if 'trễ hẹn' in txt:
                tre_hen_count += 1
            if 'Bảng 4.5' in txt:
                bang_45_count += 1
            if 'Bảng 4.3' in txt:
                bang_43_count += 1

print(f"\n--- VERIFICATION OF WORD DOCX ---")
print(f"Total 'trễ hẹn' in docx: {tre_hen_count}")
print(f"Total 'Bảng 4.5' in docx: {bang_45_count}")
print(f"Total 'Bảng 4.3' in docx: {bang_43_count}")
print(f"Môn học mentions in docx paragraphs:")
for m in mon_hoc_matches:
    print(f"  * {m}")

# Check tables metadata
print("\n--- ALL TABLES IN DOCX ---")
for idx, tbl in enumerate(doc.tables):
    rows = len(tbl.rows)
    cols = len(tbl.columns)
    sample_first_row = [cell.text.replace('\n', ' ')[:30] for cell in tbl.rows[0].cells]
    print(f"Table {idx}: {rows} rows x {cols} cols | First row: {sample_first_row}")
