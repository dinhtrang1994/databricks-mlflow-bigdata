import sys

sys.stdout.reconfigure(encoding='utf-8')
with open(r'03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'trễ hẹn' in line:
            print(f"Line {i}: {line.strip()}")
