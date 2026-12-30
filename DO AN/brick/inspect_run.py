import json
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

with open('d:/Ai/BD2/DO AN/brick/Do_An_BigData_Late_Delivery_Databricks.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

print(f"Total cells: {len(nb['cells'])}\n")
for i, cell in enumerate(nb['cells']):
    c_type = cell['cell_type']
    first_line = cell['source'][0].strip() if cell['source'] else "(empty)"
    print(f"=== Cell {i} [{c_type}] ===")
    print(f"Source preview: {first_line}")
    outputs = cell.get('outputs', [])
    print(f"Outputs count: {len(outputs)}")
    for j, out in enumerate(outputs):
        out_type = out.get('output_type', '')
        if 'text' in out:
            txt = "".join(out['text'])
            print(f"  [Output {j} text]:\n{txt[:400]}")
        elif 'data' in out:
            data_keys = list(out['data'].keys())
            print(f"  [Output {j} data keys]: {data_keys}")
            if 'text/plain' in out['data']:
                txt = "".join(out['data']['text/plain'])
                print(f"    text/plain: {txt[:300]}")
            if 'text/html' in out['data']:
                html = "".join(out['data']['text/html'])
                print(f"    text/html snippet: {html[:300]}")
    print("-" * 50)
