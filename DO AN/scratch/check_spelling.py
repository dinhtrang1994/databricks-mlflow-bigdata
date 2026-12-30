import re

files_to_check = [
    '03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md',
    '04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd',
    '03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py'
]

typo_patterns = [
    r'\b[a-zA-Z]+[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ][a-zA-Z]+\b', # dính chữ
    r'  +', # double spaces
    r'\b(?:thoả|toà|loài|loàn|xoá|hoá|toán|khoá)\b', # kiểm tra quy chuẩn chính tả
    r'[,\.\?!][a-zA-Zàáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]', # thiếu dấu cách sau dấu câu
    r'[\(\[\{][ ]+[^\s]', # khoảng trắng sau mở ngoặc
    r'[^\s][ ]+[\)\]\}]', # khoảng trắng trước đóng ngoặc
    r'\b(?:trễ hẹn|trễ hạn)\b', # kiểm tra cách dùng trễ hạn vs trễ hẹn
]

out = []
with open('03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

out.append("=== KIỂM TRA LỖI CHÍNH TẢ & DẤU CÂU TRONG MARKDOWN ===")
for i, line in enumerate(lines):
    # Thiếu khoảng trắng sau dấu phẩy/chấm (trừ số hoặc link URL)
    m = re.findall(r'([a-zA-Zà-ỹ][,\.][a-zA-Zà-ỹ])', line)
    # Lọc bỏ trường hợp số hoặc link
    m_clean = [x for x in m if not re.match(r'\d+,\d+', x) and not 'http' in line]
    if m_clean:
        out.append(f"Line {i+1}: Thiếu khoảng trắng sau dấu câu: {m_clean} -> {line.strip()[:100]}")

    # Khoảng trắng thừa trước dấu câu
    m_space_punct = re.findall(r'\s+([,\.\?!:;])', line)
    # Loại trừ trường hợp bảng markdown ' | ' hoặc danh sách
    if m_space_punct and not line.strip().startswith('|') and not line.strip().startswith('*'):
        # kiểm tra xem có phải khoảng trắng trước dấu câu thông thường
        clean_sp = [x for x in m_space_punct if not line.strip().startswith('#')]
        if clean_sp:
            pass # out.append(f"Line {i+1}: Khoảng trắng trước dấu: {clean_sp}")

# Kiểm tra sự đồng nhất giữa 'trễ hạn' và 'trễ hẹn'
content_all = "".join(lines)
tre_han = len(re.findall(r'trễ hạn', content_all, re.IGNORECASE))
tre_hen = len(re.findall(r'trễ hẹn', content_all, re.IGNORECASE))
tre_don = len(re.findall(r'giao trễ', content_all, re.IGNORECASE))
out.append(f"\nThống kê tần suất dùng từ:")
out.append(f"  'trễ hạn': {tre_han} lần")
out.append(f"  'trễ hẹn': {tre_hen} lần")
out.append(f"  'giao trễ': {tre_don} lần")

with open('scratch/spelling_report.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))

print("Spelling check finished.")
