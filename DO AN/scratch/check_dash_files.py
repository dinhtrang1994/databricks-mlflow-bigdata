import sys, re
sys.stdout.reconfigure(encoding='utf-8')

for fname in ['Mo_Dashboard_DinhNguyenHuyenTrang.html', 'index.html', 'app.js', 'style.css']:
    p = f'DinhNguyenHuyenTrang/Dashboard_DinhNguyenHuyenTrang/{fname}'
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()
    print(f'File: {fname}')
    if 'trycloudflare' in c:
        print('   - Chứa trycloudflare:', re.findall(r'https://[^\s\"\']+\.trycloudflare\.com', c))
    else:
        print('   - Không chứa link trycloudflare')
    if 'Trần Mạnh Tường' in c:
        print('   - Có tên GVHD Trần Mạnh Tường')
    if 'Đinh Nguyễn Huyền Trang' in c:
        print('   - Có tên SV Đinh Nguyễn Huyền Trang')

