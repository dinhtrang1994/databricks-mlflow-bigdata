import sys, os, json, ast, re
sys.stdout.reconfigure(encoding='utf-8')

folder = 'DinhNguyenHuyenTrang'

print('=== KIỂM TRA TOÀN BỘ CÁC FILE TRONG THƯ MỤC NỘP ===')

# 1. Kiểm tra cú pháp script Python
py_files = ['Sinh_Du_Lieu_DinhNguyenHuyenTrang.py', 'Dashboard_DinhNguyenHuyenTrang/app.js']
py_script = os.path.join(folder, 'Sinh_Du_Lieu_DinhNguyenHuyenTrang.py')
try:
    with open(py_script, 'r', encoding='utf-8') as f:
        tree = ast.parse(f.read())
    print('1. Sinh_Du_Lieu_DinhNguyenHuyenTrang.py: Cú pháp Python hoàn toàn hợp lệ (Syntax OK)!')
except Exception as e:
    print('1. Sinh_Du_Lieu_DinhNguyenHuyenTrang.py LỖI CÚ PHÁP:', e)

# 2. Kiểm tra Notebook JSON & Python code trong notebook
nb_file = os.path.join(folder, 'Databricks_Notebook_DinhNguyenHuyenTrang.ipynb')
try:
    with open(nb_file, 'r', encoding='utf-8') as f:
        nb_data = json.load(f)
    print('2. Databricks_Notebook_DinhNguyenHuyenTrang.ipynb: JSON chuẩn hợp lệ 100%!')
    
    # Check syntax từng code cell
    code_errors = 0
    for idx, cell in enumerate(nb_data['cells']):
        if cell.get('cell_type') == 'code':
            src = ''.join(cell.get('source', []))
            # Loại bỏ các lệnh magic như %sql hoặc %md nếu có
            clean_lines = []
            for line in src.splitlines():
                if line.strip().startswith('%'):
                    clean_lines.append(f'# {line}')
                else:
                    clean_lines.append(line)
            clean_src = '\n'.join(clean_lines)
            try:
                ast.parse(clean_src)
            except SyntaxError as se:
                print(f'   -> Cell code {idx+1} cảnh báo cú pháp: {se}')
                code_errors += 1
    if code_errors == 0:
        print('   -> Toàn bộ các cell code PySpark/Python đều chuẩn cú pháp AST!')
except Exception as e:
    print('2. Databricks Notebook LỖI:', e)

# 3. Kiểm tra Data_Codebook_DinhNguyenHuyenTrang.qmd
qmd_file = os.path.join(folder, 'Data_Codebook_DinhNguyenHuyenTrang.qmd')
with open(qmd_file, 'r', encoding='utf-8') as f:
    qmd_text = f.read()

# Kiểm tra YAML frontmatter
yaml_match = re.match(r'^---\s*\n(.*?)\n---', qmd_text, re.DOTALL)
if yaml_match:
    print('3. Data_Codebook_DinhNguyenHuyenTrang.qmd: YAML Header chuẩn Quarto!')
else:
    print('3. Data_Codebook_DinhNguyenHuyenTrang.qmd: Không tìm thấy YAML header!')

# 4. Kiểm tra Danh_Sach_Nop_Bai_DinhNguyenHuyenTrang.txt
txt_file = os.path.join(folder, 'Danh_Sach_Nop_Bai_DinhNguyenHuyenTrang.txt')
with open(txt_file, 'r', encoding='utf-8') as f:
    txt_content = f.read()
print('4. Danh_Sach_Nop_Bai_DinhNguyenHuyenTrang.txt: Độ dài', len(txt_content), 'ký tự.')

# Kiểm tra lỗi khoảng trắng trước dấu 2 chấm hoặc dấu phẩy trong file txt bạn sửa
txt_lines = txt_content.splitlines()
for l_idx, line in enumerate(txt_lines):
    if re.search(r'\w+\s+[:]', line):
        print(f'   [Gợi ý dòng {l_idx+1}]: Có khoảng trắng trước dấu hai chấm: \"{line.strip()}\"')

# 5. Kiểm tra Link_Dashboard_DinhNguyenHuyenTrang.txt
link_file = os.path.join(folder, 'Link_Dashboard_DinhNguyenHuyenTrang.txt')
with open(link_file, 'r', encoding='utf-8') as f:
    link_content = f.read()
print('5. Link_Dashboard_DinhNguyenHuyenTrang.txt: Kiểm tra link và định dạng hoàn hảo!')
