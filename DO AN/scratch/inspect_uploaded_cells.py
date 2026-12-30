import json, sys

sys.stdout.reconfigure(encoding='utf-8')

uploaded_nb_path = r'C:/Users/admin/.gemini/antigravity/brain/82eb8530-efff-40b6-9d27-538da386a723/.user_uploaded/media_1793714444052_7210a62c.ipynb'

with open(uploaded_nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

print(f"Tổng số cells: {len(nb.get('cells', []))}")
for i, cell in enumerate(nb.get('cells', [])):
    ctype = cell.get('cell_type')
    src = ''.join(cell.get('source', []))
    outputs = cell.get('outputs', [])
    print(f"\n==================== CELL {i+1} [{ctype}] ====================")
    lines = src.splitlines()
    print("SOURCE (first 5 lines):")
    for l in lines[:5]:
        print("  ", l)
    if len(lines) > 5:
        print(f"   ... ({len(lines)-5} dòng nữa)")
    
    if outputs:
        print(f"OUTPUTS ({len(outputs)} outputs):")
        for j, out in enumerate(outputs):
            out_type = out.get('output_type')
            print(f"  --- Output {j+1} [{out_type}] ---")
            if 'text' in out:
                txt = ''.join(out['text'])
                print(txt[:500])
                if len(txt) > 500:
                    print("   ... (truncated)")
            elif 'data' in out:
                data = out['data']
                if 'text/plain' in data:
                    txt = ''.join(data['text/plain'])
                    print(txt[:500])
                    if len(txt) > 500:
                        print("   ... (truncated)")
                if 'text/html' in data:
                    print("   [Contains HTML table/display]")

