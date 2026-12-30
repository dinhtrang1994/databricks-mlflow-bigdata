with open('03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

with open('scratch/docx_images_added.txt', 'w', encoding='utf-8') as out:
    for i, line in enumerate(lines):
        if 'add_figure' in line or 'images/' in line or 'dashboard_' in line or 'databricks_chart' in line:
            out.write(f"Line {i+1}: {line}")

print("Image search done.")
