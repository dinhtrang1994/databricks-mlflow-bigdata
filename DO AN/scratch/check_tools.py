import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
p = r'C:\Users\admin\.gemini\antigravity-ide\brain\a9226573-443c-4470-b941-557eb01802f4\.system_generated\logs\transcript.jsonl'
with open(p, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(94, len(lines)):
    obj = json.loads(lines[i])
    calls = obj.get('tool_calls', [])
    for c in calls:
        print(f"Step {i}: {c.get('name')}")
        params = c.get('parameters', {})
        for k in ['TargetFile', 'CommandLine', 'Instruction', 'Description']:
            if k in params:
                print(f"   {k}: {params[k]}")
