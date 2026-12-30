import sys
import shutil
import os
import docx

sys.stdout.reconfigure(encoding='utf-8')

doc_path = r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx"
backup_path = r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY_backup_p171819.docx"

if not os.path.exists(backup_path):
    shutil.copy2(doc_path, backup_path)
    print(f"Created backup at {backup_path}")
else:
    print(f"Backup already exists at {backup_path}")

doc = docx.Document(doc_path)

print(f"Total tables: {len(doc.tables)}")

removed = False
for t_idx, table in enumerate(doc.tables[:3]):
    print(f"\n--- Checking Table {t_idx} (rows: {len(table.rows)}) ---")
    for r_idx, row in enumerate(table.rows):
        cell_texts = [c.text.strip().replace('\n', ' ') for c in row.cells]
        print(f"  Row {r_idx}: {cell_texts}")
        combined = " ".join(cell_texts).lower()
        if "tên học phần" in combined or "tên môn học" in combined:
            print(f"\n>>> FOUND ROW TO REMOVE in Table {t_idx}, Row {r_idx}: {cell_texts}")
            tr = row._tr
            tr.getparent().remove(tr)
            removed = True
            print(">>> Successfully removed row from XML tree!")
            break

if removed:
    doc.save(doc_path)
    print(f"\nSuccessfully saved updated document to: {doc_path}")
else:
    print("\nWARNING: Could not find any row with 'tên học phần' or 'tên môn học' in first 3 tables.")

# Verify Table 1 rows now
print("\n--- Verifying Table 1 rows after modification ---")
doc_check = docx.Document(doc_path)
for r_idx, row in enumerate(doc_check.tables[1].rows):
    cell_texts = [c.text.strip().replace('\n', ' ') for c in row.cells]
    print(f"  Row {r_idx}: {cell_texts}")
