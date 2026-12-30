import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
p = r'C:\Users\admin\.gemini\antigravity-ide\brain\a9226573-443c-4470-b941-557eb01802f4\.system_generated\logs\transcript.jsonl'
with open(p, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(93, len(lines)):
    obj = json.loads(lines[i])
    typ = obj.get('type')
    calls = obj.get('tool_calls', [])
    content = obj.get('content', '')
    if typ == 'USER_INPUT':
        print(f"\n=== USER INPUT [{i}] ===")
        print(content)
    elif typ == 'PLANNER_RESPONSE':
        if content:
            print(f"\n=== PLANNER [{i}] ===")
            print(content)
        for c in calls:
            print(f"TOOL: {c.get('name')}({json.dumps(c.get('parameters', {}), ensure_ascii=False)[:300]})")
