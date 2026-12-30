import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

with open('03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_toc = False
in_tbl = False
in_fig = False

referenced_bookmarks = {}

for line in lines:
    if 'toc_items = [' in line:
        in_toc = True
        continue
    if in_toc:
        if ']' in line:
            in_toc = False
        else:
            m = re.search(r"\(([^,]+),\s*(\d+),\s*(\d+),\s*['\"](bm_\w+)['\"]\)", line)
            if m:
                referenced_bookmarks[m.group(4)] = ('TOC', m.group(1).strip("'\""), m.group(2))
    
    if 'tables_list = [' in line:
        in_tbl = True
        continue
    if in_tbl:
        if ']' in line:
            in_tbl = False
        else:
            m = re.search(r"\(([^,]+),\s*(\d+),\s*['\"](bm_\w+)['\"]\)", line)
            if m:
                referenced_bookmarks[m.group(3)] = ('TABLE', m.group(1).strip("'\""), m.group(2))

    if 'figures_list = [' in line:
        in_fig = True
        continue
    if in_fig:
        if ']' in line:
            in_fig = False
        else:
            m = re.search(r"\(([^,]+),\s*(\d+),\s*['\"](bm_\w+)['\"]\)", line)
            if m:
                referenced_bookmarks[m.group(3)] = ('FIGURE', m.group(1).strip("'\""), m.group(2))

print(f"Total bookmarks referenced in TOC/Tables/Figures: {len(referenced_bookmarks)}")

# Now find where bookmarks are actually created in the body
# Note: we should check the full text for add_bookmark, add_chapter_title, add_section_h2, add_section_h3, add_image_with_caption
# Let's search across all lines outside the 3 lists
anchored = {}
for idx, line in enumerate(lines, 1):
    # skip lines 820-905 (the TOC and lists definitions)
    if 820 <= idx <= 905:
        continue
    matches = re.findall(r"['\"](bm_\w+)['\"]", line)
    for b in matches:
        if b not in anchored:
            anchored[b] = (idx, line.strip())

print(f"Total distinct bookmarks anchored in body: {len(anchored)}")

missing = set(referenced_bookmarks.keys()) - set(anchored.keys())
print("\n=== BOOKMARKS REFERENCED BUT MISSING IN BODY ===")
for m in sorted(missing):
    kind, title, pg = referenced_bookmarks[m]
    print(f"MISSING: {m} -> [{kind}] (Page {pg}) '{title}'")

print("\n=== BOOKMARKS ANCHORED IN BODY BUT NOT IN LISTS ===")
extra = set(anchored.keys()) - set(referenced_bookmarks.keys())
for e in sorted(extra):
    idx, l = anchored[e]
    print(f"EXTRA: {e} at line {idx}: {l[:60]}")
