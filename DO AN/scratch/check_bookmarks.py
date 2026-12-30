import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

with open('03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find all bookmarks anchored in document body
# They are added via add_chapter_title(..., 'bm_...'), add_section_h2(..., 'bm_...'), add_section_h3(..., 'bm_...'), add_image_with_caption(..., bm_name='bm_...'), or add_bookmark(p, 'bm_...')
defined_bookmarks = set(re.findall(r"['\"](bm_\w+)['\"]", content))
print("All found bm_ tokens in script:", len(defined_bookmarks))

# Let's see the bookmarks actually anchored to headings/images/tables (excluding toc_items/tables_list/figures_list definitions)
body_bookmarks = set()
for line in content.split('\n'):
    if any(k in line for k in ['toc_items =', 'tables_list =', 'figures_list =']):
        continue
    # find bm_ in function calls
    m = re.findall(r"(?:add_chapter_title|add_section_h2|add_section_h3|add_image_with_caption|add_bookmark)\([^)]*['\"](bm_\w+)['\"]", line)
    for b in m:
        body_bookmarks.add(b)

print(f"Bookmarks anchored in document body: {len(body_bookmarks)}")
for b in sorted(body_bookmarks):
    print(f"  - {b}")
