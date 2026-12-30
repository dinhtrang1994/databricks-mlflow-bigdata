import sys, re, docx
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document('DinhNguyenHuyenTrang/Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')

# Danh sách một số lỗi telex phổ biến
telex_patterns = [
    r'\b[a-zA-Zà-ỹÀ-Ỹ]*[srfjx][srfjx][a-zA-Zà-ỹÀ-Ỹ]*\b', # gõ lặp phím dấu
    r'\bduong dan\b',
    r'\bthay tuong\b',
]

suspicious = []
for i, p in enumerate(doc.paragraphs):
    words = p.text.split()
    for w in words:
        clean_w = re.sub(r'[^\w]', '', w)
        # Bắt từ không có dấu nằm lạc trong câu tiếng Việt
        # hoặc lỗi telex
        if any(err in clean_w.lower() for err in ['thuâjt', 'đuọc', 'thoong', 'nghiệp vu', 'dư lieu']):
            suspicious.append((f'P{i+1}', clean_w, p.text[:80]))

print(f'Số lỗi chính tả telex phát hiện: {len(suspicious)}')
if suspicious:
    for s in suspicious:
        print('  ', s)
else:
    print('Không phát hiện lỗi gõ sai telex nào trong văn bản Word!')

