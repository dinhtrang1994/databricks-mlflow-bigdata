import os
import re

md_file = '03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md'
py_file = '03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py'
qmd_file = '04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd'

out = []

out.append("=== 1. KIỂM TRA TÊN MÔN HỌC & ĐỀ TÀI THEO AGENTS.MD ===")
for fpath in [md_file, py_file, qmd_file]:
    if os.path.exists(fpath):
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        ai_in_course = re.findall(r'Dữ Liệu Lớn (?:và|&)? ?(?:Trí tuệ nhân tạo|AI)', content, re.IGNORECASE)
        out.append(f"{fpath}: Có dính AI/Trí tuệ nhân tạo vào tên môn học: {ai_in_course}")
        sic_matches = re.findall(r'Samsung Innovation Campus[^\n\)]*', content, re.IGNORECASE)
        out.append(f"  Samsung Innovation Campus matches: {len(sic_matches)}")

out.append("\n=== 2. KIỂM TRA ĐÁNH SỐ BẢNG VÀ HÌNH (FIGURES & TABLES) TRONG MARKDOWN ===")
with open(md_file, 'r', encoding='utf-8') as f:
    md_content = f.read()

# TOC section
toc_end = md_content.find("## CHƯƠNG 1:")
toc_part = md_content[:toc_end]
body_part = md_content[toc_end:]

tables_in_toc = re.findall(r'Bảng \d+\.\d+', toc_part)
tables_in_body = re.findall(r'Bảng \d+\.\d+', body_part)
out.append(f"Bảng trong TOC: {list(dict.fromkeys(tables_in_toc))}")
out.append(f"Bảng trong thân bài: {list(dict.fromkeys(tables_in_body))}")

figs_in_toc = re.findall(r'Hình \d+\.\d+', toc_part)
figs_in_body = re.findall(r'Hình \d+\.\d+', body_part)
out.append(f"Hình trong TOC: {list(dict.fromkeys(figs_in_toc))}")
out.append(f"Hình trong thân bài: {list(dict.fromkeys(figs_in_body))}")

out.append("\n=== 3. KIỂM TRA SỐ LIỆU TOÁN HỌC & LOGIC ===")
# Check sum of shipments
# 1. Shipping modes:
# Air Standard: 200,073
# Trucking: 35,174
# Ocean Container: 90,213
# Air Express: 174,540
modes_sum = 200073 + 35174 + 90213 + 174540
out.append(f"Tổng đơn theo 4 phương thức vận chuyển: {modes_sum:,} (Kỳ vọng: 500,000)")

# 2. Carrier partners:
# DHL: 99,712
# CJ: 100,008
# UPS: 100,153
# SDS: 100,149
# FedEx: 99,978
carriers_sum = 99712 + 100008 + 100153 + 100149 + 99978
out.append(f"Tổng đơn theo 5 hãng vận tải: {carriers_sum:,} (Kỳ vọng: 500,000)")

# 3. IoT sensors:
# Kép: 906
# Shock: 28,988
# Normal: 455,705
# Thermal: 14,401
iot_sum = 906 + 28988 + 455705 + 14401
out.append(f"Tổng đơn theo 4 trạng thái IoT: {iot_sum:,} (Kỳ vọng: 500,000)")

# 4. Train / Test:
# Train: 400,445
# Test: 99,555
split_sum = 400445 + 99555
out.append(f"Tổng đơn Train + Test: {split_sum:,} (Kỳ vọng: 500,000)")

# 5. Financial numbers:
# Total: 500,000
# Delayed: 57.8% = 289,000
# SLA penalty & costs: $300 - $800 / delayed shipment
# $300 * 289,000 = $86,700,000
# Reduction 25% - 35%:
# 25% * $86M = $21.5M
# 35% * $86M = $30.1M
out.append("Tính toán tài chính:")
out.append(f"  500,000 * 57.8% = {500000 * 0.578:,.0f} đơn trễ")
out.append(f"  289,000 * $300 = ${289000 * 300:,.0f} (tương đương 86.7 triệu USD)")
out.append(f"  Tiết kiệm 25%: ${86000000 * 0.25:,.0f} (21.5 triệu USD)")
out.append(f"  Tiết kiệm 35%: ${86000000 * 0.35:,.0f} (30.1 triệu USD)")

with open('scratch/consistency_report.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))

print("Report generated successfully.")
