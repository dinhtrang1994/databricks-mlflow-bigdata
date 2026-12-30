import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
p = r'C:\Users\admin\.gemini\antigravity-ide\brain\a9226573-443c-4470-b941-557eb01802f4\.system_generated\logs\transcript.jsonl'
with open(p, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(110, len(lines)):
    obj = json.loads(lines[i])
    print(f"=== STEP {i} ===")
    print("TYPE:", obj.get("type"))
    if obj.get("content"):
        print("CONTENT:", obj.get("content")[:500])
    calls = obj.get("tool_calls", [])
    for c in calls:
        print("TOOL CALL:", c.get("name"))
        params = c.get("parameters", {})
        print("PARAMS:", {k: v for k, v in params.items() if k != "ReplacementChunks"})
        if "ReplacementChunks" in params:
            print("CHUNKS COUNT:", len(params["ReplacementChunks"]))
            for chunk in params["ReplacementChunks"]:
                print("  Target:", repr(chunk.get("TargetContent")[:100]))
                print("  Replac:", repr(chunk.get("ReplacementContent")[:100]))
