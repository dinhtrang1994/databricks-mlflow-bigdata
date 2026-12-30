import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

with open('03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Map each line to its page number
line_to_page = {}
curr_page = 1
for idx, line in enumerate(lines, 1):
    if 'doc.add_page_break()' in line:
        curr_page += 1
    line_to_page[idx] = curr_page

# Find every bookmark definition line
bm_defs = {}
for idx, line in enumerate(lines, 1):
    # Ignore list definitions
    if 825 <= idx <= 902:
        continue
    # find bm_
    matches = re.findall(r"['\"](bm_\w+)['\"]", line)
    for b in matches:
        if b not in bm_defs:
            bm_defs[b] = (idx, line_to_page[idx], line.strip())

# Now parse toc_items, tables_list, figures_list
toc_items = []
tables_list = []
figures_list = []

in_toc = False
in_tbl = False
in_fig = False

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
                toc_items.append((m.group(1).strip("'\""), int(m.group(2)), int(m.group(3)), m.group(4)))

    if 'tables_list = [' in line:
        in_tbl = True
        continue
    if in_tbl:
        if ']' in line:
            in_tbl = False
        else:
            m = re.search(r"\(([^,]+),\s*(\d+),\s*['\"](bm_\w+)['\"]\)", line)
            if m:
                tables_list.append((m.group(1).strip("'\""), int(m.group(2)), m.group(3)))

    if 'figures_list = [' in line:
        in_fig = True
        continue
    if in_fig:
        if ']' in line:
            in_fig = False
        else:
            m = re.search(r"\(([^,]+),\s*(\d+),\s*['\"](bm_\w+)['\"]\)", line)
            if m:
                figures_list.append((m.group(1).strip("'\""), int(m.group(2)), m.group(3)))

print("=== AUDIT TOC ITEMS ===")
for title, pg, lvl, bm in toc_items:
    if bm in bm_defs:
        actual_line, actual_pg, raw_line = bm_defs[bm]
        match_pg = "OK" if pg == actual_pg else f"MISMATCH! (TOC says {pg}, actual is {actual_pg})"
        print(f"[{match_pg}] Lvl {lvl} | P.{pg} -> Actual P.{actual_pg} (L.{actual_line}) | BM: {bm} | '{title}'")
    else:
        print(f"[MISSING BM!] Lvl {lvl} | P.{pg} | BM: {bm} | '{title}'")

print("\n=== AUDIT TABLES LIST ===")
for title, pg, bm in tables_list:
    if bm in bm_defs:
        actual_line, actual_pg, raw_line = bm_defs[bm]
        match_pg = "OK" if pg == actual_pg else f"MISMATCH! (List says {pg}, actual is {actual_pg})"
        print(f"[{match_pg}] P.{pg} -> Actual P.{actual_pg} (L.{actual_line}) | BM: {bm} | '{title}'")
    else:
        print(f"[MISSING BM!] P.{pg} | BM: {bm} | '{title}'")

print("\n=== AUDIT FIGURES LIST ===")
for title, pg, bm in figures_list:
    if bm in bm_defs:
        actual_line, actual_pg, raw_line = bm_defs[bm]
        match_pg = "OK" if pg == actual_pg else f"MISMATCH! (List says {pg}, actual is {actual_pg})"
        print(f"[{match_pg}] P.{pg} -> Actual P.{actual_pg} (L.{actual_line}) | BM: {bm} | '{title}'")
    else:
        print(f"[MISSING BM!] P.{pg} | BM: {bm} | '{title}'")
