import json
import base64
import os

with open('d:/Ai/BD2/DO AN/brick/Do_An_BigData_Late_Delivery_Databricks.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

img_dir = 'd:/Ai/BD2/DO AN/03_Bao_Cao_Tieu_Luan/images'
os.makedirs(img_dir, exist_ok=True)
qmd_img_dir = 'd:/Ai/BD2/DO AN/04_Tai_Lieu_QMD/images'
os.makedirs(qmd_img_dir, exist_ok=True)

# Extract images from cells
saved_images = []
for i, cell in enumerate(nb['cells']):
    for j, out in enumerate(cell.get('outputs', [])):
        data = out.get('data', {})
        if 'image/png' in data:
            img_b64 = data['image/png']
            img_bytes = base64.b64decode(img_b64)
            img_name = f'databricks_chart_cell_{i}.png'
            p1 = os.path.join(img_dir, img_name)
            p2 = os.path.join(qmd_img_dir, img_name)
            with open(p1, 'wb') as f_out:
                f_out.write(img_bytes)
            with open(p2, 'wb') as f_out:
                f_out.write(img_bytes)
            saved_images.append(p1)
            print(f"Saved image from Cell {i} to {p1} ({len(img_bytes)} bytes)")

print("\n--- EXTRACTING HTML TABLES ---")
for i, cell in enumerate(nb['cells']):
    for j, out in enumerate(cell.get('outputs', [])):
        data = out.get('data', {})
        if 'text/html' in data:
            html = "".join(data['text/html'])
            print(f"\n=== Cell {i} Table Output ===")
            print(html[:500])
