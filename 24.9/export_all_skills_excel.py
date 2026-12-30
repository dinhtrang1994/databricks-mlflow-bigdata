import sys
sys.stdout.reconfigure(encoding='utf-8')

import os
import re
import pandas as pd
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

# Đường dẫn các thư mục skills
config_skills_dir = r"C:\Users\admin\.gemini\config\skills"
builtin_skills_dir = r"C:\Users\admin\.gemini\antigravity-ide\builtin\skills"

skills_list = []

def parse_skill_md(file_path, source_type):
    if not os.path.exists(file_path):
        return None
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception as e:
        return None
    
    # Trích xuất YAML frontmatter
    name = ""
    description = ""
    
    match = re.search(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if match:
        fm = match.group(1)
        name_match = re.search(r"^name:\s*(.*?)$", fm, re.MULTILINE)
        if name_match:
            name = name_match.group(1).strip()
            
        desc_match = re.search(r"^description:\s*(.*?)$", fm, re.MULTILINE | re.DOTALL)
        if desc_match:
            description = desc_match.group(1).strip()
            # Làm sạch khoảng trắng/xuống dòng thừa
            description = " ".join(description.split())
    
    folder_name = os.path.basename(os.path.dirname(file_path))
    if not name:
        name = folder_name
        
    # Tách từ khóa kích hoạt nếu có "Kích hoạt khi..."
    trigger_text = ""
    if "Kích hoạt khi" in description:
        parts = description.split("Kích hoạt khi", 1)
        main_desc = parts[0].strip().rstrip(".")
        trigger_text = "Kích hoạt khi " + parts[1].strip()
    else:
        main_desc = description
        
    # Phân loại chuyên mục tự động
    category = "Khác"
    lower_name = (name + " " + folder_name).lower()
    
    if any(k in lower_name for k in ["saas", "landing", "auth", "payment", "vietqr", "sepay", "paypal", "webhook", "chat", "pwa", "theme"]):
        category = "SaaS & Phát Triển Web"
    elif any(k in lower_name for k in ["nckh", "chuong", "smartpls", "pls", "spss", "thang-do", "trich-dan", "introduction", "phu-luc"]):
        category = "Nghiên Cứu Khoa Học & Học Thuật"
    elif any(k in lower_name for k in ["logistics", "chuoi-cung-ung", "du-bao", "mrp", "cpm", "dinh-gia", "co-phieu"]):
        category = "Logistics & Tài Chính Định Lượng"
    elif any(k in lower_name for k in ["machine-learning", "pyspark", "bigdata", "spark", "ai", "transcribe", "crawler"]):
        category = "AI, Machine Learning & Dữ Liệu"
    elif any(k in lower_name for k in ["docx", "pptx", "xlsx", "pdf", "slide", "word", "excel", "presentation"]):
        category = "Xử Lý Văn Bản & Tài Liệu Office"
    elif any(k in lower_name for k in ["vps", "docker", "deploy", "nginx", "tunnel", "git", "mysql", "nosql", "setup", "backup"]):
        category = "Hệ Thống, VPS & DevOps"
    elif any(k in lower_name for k in ["cv", "on-tap", "thi", "dich-thuat", "ho-so"]):
        category = "Sự Nghiệp & Ôn Thi Học Tập"
    elif any(k in lower_name for k in ["antigravity", "agy", "skill-creator", "optimizer", "system"]):
        category = "Công Cụ Antigravity Core"
        
    return {
        "Tên Thư Mục": folder_name,
        "Tên Skill (YAML)": name,
        "Phân Loại": category,
        "Mô Tả Chức Năng": main_desc,
        "Từ Khóa Kích Hoạt": trigger_text,
        "Nguồn": source_type,
        "Đường Dẫn SKILL.md": file_path
    }

# 1. Quét thư mục config skills
if os.path.exists(config_skills_dir):
    for item in sorted(os.listdir(config_skills_dir)):
        item_path = os.path.join(config_skills_dir, item)
        if os.path.isdir(item_path):
            md_path = os.path.join(item_path, "SKILL.md")
            parsed = parse_skill_md(md_path, "Custom Config")
            if parsed:
                skills_list.append(parsed)

# 2. Quét thư mục builtin skills
if os.path.exists(builtin_skills_dir):
    for item in sorted(os.listdir(builtin_skills_dir)):
        item_path = os.path.join(builtin_skills_dir, item)
        if os.path.isdir(item_path):
            md_path = os.path.join(item_path, "SKILL.md")
            parsed = parse_skill_md(md_path, "Built-in Antigravity")
            if parsed:
                skills_list.append(parsed)

print(f"Tổng số skills thu thập được: {len(skills_list)}")

# Tạo DataFrame
df = pd.DataFrame(skills_list)
# Sắp xếp theo Phân Loại, sau đó theo Tên Skill
df = df.sort_values(by=["Phân Loại", "Tên Skill (YAML)"]).reset_index(drop=True)
df.insert(0, "STT", range(1, len(df) + 1))

# Xuất ra Excel với openpyxl
output_file = "Danh_Sach_Toan_Bo_Skills_Antigravity.xlsx"
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Toàn Bộ Skills"

# Tiêu đề bảng lớn
ws.merge_cells("A1:H1")
title_cell = ws["A1"]
title_cell.value = f"DANH MỤC TOÀN BỘ KỸ NĂNG (SKILLS) HỆ THỐNG ANTIGRAVITY (TỔNG CỘNG: {len(df)} SKILLS)"
title_cell.font = Font(name="Arial", size=14, bold=True, color="FFFFFF")
title_cell.fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
title_cell.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[1].height = 42

# Headers
headers = list(df.columns)
ws.append(headers)
header_row = ws[2]
ws.row_dimensions[2].height = 30

for cell in header_row:
    cell.font = Font(name="Arial", size=11, bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

thin_border = Border(
    left=Side(style='thin', color='D9D9D9'),
    right=Side(style='thin', color='D9D9D9'),
    top=Side(style='thin', color='D9D9D9'),
    bottom=Side(style='thin', color='D9D9D9')
)

fill_even = PatternFill(start_color="F9FAFB", end_color="F9FAFB", fill_type="solid")
fill_white = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")

for row_idx, row_data in df.iterrows():
    row_num = row_idx + 3
    ws.append(list(row_data))
    ws.row_dimensions[row_num].height = 45
    current_fill = fill_even if row_idx % 2 == 1 else fill_white
    
    for col_idx in range(1, len(headers) + 1):
        c = ws.cell(row=row_num, column=col_idx)
        c.font = Font(name="Arial", size=10)
        c.border = thin_border
        c.fill = current_fill
        
        # Căn chỉnh
        if col_idx in [1, 7]: # STT, Nguồn
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        elif col_idx in [2, 3]: # Tên thư mục, Tên Skill
            c.font = Font(name="Arial", size=10, bold=True, color="1F4E79")
            c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        elif col_idx == 4: # Phân loại
            c.font = Font(name="Arial", size=10, bold=True, color="006600")
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        else:
            c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

# Tự động bật bộ lọc AutoFilter
ws.auto_filter.ref = f"A2:H{len(df) + 2}"

# Đặt độ rộng cột
column_widths = {
    'A': 8,   # STT
    'B': 30,  # Tên Thư Mục
    'C': 30,  # Tên Skill (YAML)
    'D': 28,  # Phân Loại
    'E': 55,  # Mô Tả Chức Năng
    'F': 50,  # Từ Khóa Kích Hoạt
    'G': 18,  # Nguồn
    'H': 65   # Đường Dẫn SKILL.md
}

for col_letter, width in column_widths.items():
    ws.column_dimensions[col_letter].width = width

wb.save(output_file)
print(f"Đã xuất thành công toàn bộ {len(df)} skills ra file: {output_file}")
