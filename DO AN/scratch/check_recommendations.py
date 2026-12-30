import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
p = r'C:\Users\admin\.gemini\antigravity-ide\brain\a9226573-443c-4470-b941-557eb01802f4\.system_generated\logs\transcript.jsonl'
with open(p, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    obj = json.loads(line)
    if obj.get('type') == 'PLANNER_RESPONSE':
        c = obj.get('content', '')
        if 'TỔNG KẾT & DANH SÁCH HÀNH ĐỘNG KHUYẾN NGHỊ' in c:
            print(f"Found in step {i}:")
            print(c[c.find('TỔNG KẾT & DANH SÁCH HÀNH ĐỘNG KHUYẾN NGHỊ'):])
