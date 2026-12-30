import os
import docx
from docx.shared import Pt

output_dir = r"d:\Ai\BD2\baitapvenha"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

files = [
    r"d:\Ai\BD2\bigData-20260611T032120Z-3-001\bigData\Chap01- Introduction to Big Data\SinhVien\Exercises\exercise-session-01.md",
    r"d:\Ai\BD2\bigData-20260611T032120Z-3-001\bigData\Chap01- Introduction to Big Data\SinhVien\Exercises\exercise-session-02.md",
    r"d:\Ai\BD2\bigData-20260611T032120Z-3-001\bigData\Chap02-Fundamentals of big data\SinhVien\Exercises\exercise-session-03.md",
    r"d:\Ai\BD2\bigData-20260611T032120Z-3-001\bigData\Chap02-Fundamentals of big data\SinhVien\Exercises\exercise-session-04.md",
    r"d:\Ai\BD2\bigData-20260611T032120Z-3-001\bigData\Chap02-Fundamentals of big data\SinhVien\Exercises\exercise-session-05.md"
]

for file_path in files:
    doc = docx.Document()
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(11)
    
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    in_code_block = False
    code_text = ""

    for line in lines:
        line = line.rstrip('\n')
        
        if line.startswith('```'):
            if not in_code_block:
                in_code_block = True
                code_text = ""
            else:
                in_code_block = False
                p = doc.add_paragraph(code_text)
                for run in p.runs:
                    run.font.name = 'Courier New'
                code_text = ""
            continue
            
        if in_code_block:
            code_text += line + '\n'
            continue
            
        if line.startswith('# '):
            doc.add_heading(line[2:].replace('*', ''), level=0)
        elif line.startswith('## '):
            doc.add_heading(line[3:].replace('*', ''), level=1)
        elif line.startswith('### '):
            doc.add_heading(line[4:].replace('*', ''), level=2)
        elif line.startswith('- '):
            doc.add_paragraph(line[2:], style='List Bullet')
        elif line.strip() == '---':
            doc.add_page_break()
        elif not line.strip():
            pass
        else:
            doc.add_paragraph(line)
            
    base_name = os.path.basename(file_path).replace('.md', '.docx')
    output_path = os.path.join(output_dir, base_name)
    doc.save(output_path)
    print(f"Generated {output_path}")

