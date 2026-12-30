import os

current_dir = '06_Dashboard'
target_dir = 'DinhNguyenHuyenTrang/Dashboard_DinhNguyenHuyenTrang'

with open('06_Dashboard/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

with open('06_Dashboard/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

with open('06_Dashboard/chart.min.js', 'r', encoding='utf-8') as f:
    chart_js = f.read()

with open('06_Dashboard/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# 1. Thay thế CSS
css_tag = f"<style>\n/* EMBEDDED SAMSUNG ONE UI DESIGN SYSTEM */\n{css}\n</style>"
html = html.replace('<link rel="stylesheet" href="style.css">', css_tag)

# 2. Thay thế Chart.js CDN
chart_tag = f"<script>\n/* EMBEDDED CHART.JS ENGINE */\n{chart_js}\n</script>"
html = html.replace('<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>', chart_tag)

# 3. Thay thế app.js
app_tag = f"<script>\n/* EMBEDDED SCM CONTROL TOWER JAVASCRIPT ENGINE */\n{app_js}\n</script>"
html = html.replace('<script src="app.js"></script>', app_tag)

# Lưu vào Dashboard_DinhNguyenHuyenTrang
out_standalone = os.path.join(target_dir, 'Mo_Dashboard_DinhNguyenHuyenTrang.html')
with open(out_standalone, 'w', encoding='utf-8') as f:
    f.write(html)

# Đồng thời lưu vào index.html trong Dashboard_DinhNguyenHuyenTrang
with open(os.path.join(target_dir, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(html)

# Và đưa luôn 1 bản Mo_Dashboard_DinhNguyenHuyenTrang.html ra ngay thư mục gốc DinhNguyenHuyenTrang/ để Thầy không cần vào thư mục con!
root_standalone = 'DinhNguyenHuyenTrang/Mo_Dashboard_DinhNguyenHuyenTrang.html'
with open(root_standalone, 'w', encoding='utf-8') as f:
    f.write(html)

# Cập nhật cả ở 06_Dashboard/index.html (hoặc tạo file standalone)
with open('06_Dashboard/Mo_Dashboard_Standalone.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Successfully created 100% Self-Contained Standalone HTML files!')
print('Size of Mo_Dashboard_DinhNguyenHuyenTrang.html:', os.path.getsize(out_standalone), 'bytes')

