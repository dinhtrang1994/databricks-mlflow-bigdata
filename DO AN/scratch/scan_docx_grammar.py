import sys, os, re, json
import docx

sys.stdout.reconfigure(encoding='utf-8')

folder = 'DinhNguyenHuyenTrang'

print('=== 1. KIỂM TRA LỖI CHÍNH TẢ, KHOẢNG TRẮNG, DẤU CÂU TRONG FILE DOCX ===')
doc_path = os.path.join(folder, 'Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')
doc = docx.Document(doc_path)

punct_errors = []
typos = []
spacing_issues = []

# Regex bắt lỗi khoảng trắng trước dấu câu: từ + dấu cách + (, hoặc . hoặc : hoặc ;)
punct_regex = re.compile(r'\w+\s+[,.:;!?]')
double_space_regex = re.compile(r'[^\s]\s{2,}[^\s]')

for i, p in enumerate(doc.paragraphs):
    text = p.text
    if not text.strip(): continue
    
    # Bắt lỗi dấu câu
    m_p = punct_regex.findall(text)
    if m_p:
        # Lọc bớt trường hợp đặc biệt như số liệu hoặc bullet
        punct_errors.append((f'P{i+1}', m_p[:3], text[:80]))
        
    # Bắt double space
    # if double_space_regex.search(text):
    #     spacing_issues.append((f'P{i+1}', text[:60]))

for t_idx, t in enumerate(doc.tables):
    for r_idx, r in enumerate(t.rows):
        for c_idx, c in enumerate(r.cells):
            ctext = c.text
            if not ctext.strip(): continue
            m_p = punct_regex.findall(ctext)
            if m_p:
                punct_errors.append((f'T{t_idx}_R{r_idx}_C{c_idx}', m_p[:3], ctext[:60]))

print(f'Tìm thấy {len(punct_errors)} vị trí có khoảng trắng trước dấu câu:')
for loc, errs, snippet in punct_errors[:15]:
    print(f'  [{loc}] Lỗi: {errs} trong \"{snippet}...\"')

print('\n=== 2. KIỂM TRA TỪ NGỮ XƯNG HÔ VÀ HÀNH VĂN TRONG FILE DOCX ===')
author_terms = {'em': 0, 'chúng em': 0, 'chúng tôi': 0, 'tác giả': 0, 'nhóm': 0, 'nhóm tác giả': 0}
for p in doc.paragraphs:
    words = re.findall(r'\b[a-zA-Zà-ỹÀ-Ỹ_]+\b', p.text.lower())
    for w in words:
        if w in author_terms:
            author_terms[w] += 1

print('Tần suất xưng hô trong Báo cáo Word:', author_terms)
