import sys, json
sys.stdout.reconfigure(encoding='utf-8')

with open('DinhNguyenHuyenTrang/Databricks_Notebook_DinhNguyenHuyenTrang.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

total_cells = len(nb['cells'])
print(f'Notebook có tổng cộng {total_cells} cells.')
for i, cell in enumerate(nb['cells']):
    ctype = cell.get('cell_type')
    src = ''.join(cell.get('source', []))
    lines = [l.strip() for l in src.splitlines() if l.strip()]
    header = lines[0] if lines else '(empty)'
    print(f'Cell {i+1} [{ctype}]: {header[:100]}')
