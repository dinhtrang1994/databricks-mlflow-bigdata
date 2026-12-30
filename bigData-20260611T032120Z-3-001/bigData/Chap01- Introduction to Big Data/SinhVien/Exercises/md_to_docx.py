import docx
from docx.shared import Pt, RGBColor
import re

doc = docx.Document()
style = doc.styles['Normal']
font = style.font
font.name = 'Arial'
font.size = Pt(11)

with open('exercise-session-01.md', 'r', encoding='utf-8') as f:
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
            # Use Courier New for code blocks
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
        # empty line
        pass
    else:
        # normal paragraph
        doc.add_paragraph(line)

doc.save('exercise-session-01.docx')
print("Successfully generated exercise-session-01.docx")
