import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
p = r'C:\Users\admin\.gemini\antigravity-ide\brain\a9226573-443c-4470-b941-557eb01802f4\.system_generated\logs\transcript.jsonl'
with open(p, 'r', encoding='utf-8') as f:
    lines = f.readlines()

second_user_idx = -1
for i, line in enumerate(lines):
    if 'ok bạn hãy làm theo đề xuất' in line:
        second_user_idx = i
        break

print(f"Second user input found at line {second_user_idx}")
for i in range(second_user_idx, len(lines)):
    obj = json.loads(lines[i])
    typ = obj.get('type')
    calls = obj.get('tool_calls', [])
    content = obj.get('content', '')
    if typ in ['USER_INPUT', 'PLANNER_RESPONSE']:
        print(f"[{i}] {typ}: {content[:400]}")
    if calls:
        for c in calls:
            print(f"[{i}] Tool call: {c.get('name')} - {c.get('parameters', {}).get('toolSummary')}")
