import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()
section = doc.sections[0]
pgBorders = parse_xml(
    f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page" w:display="firstPage">\n'
    f'  <w:top w:val="double" w:sz="18" w:space="24" w:color="102C57"/>\n'
    f'  <w:left w:val="double" w:sz="18" w:space="24" w:color="102C57"/>\n'
    f'  <w:bottom w:val="double" w:sz="18" w:space="24" w:color="102C57"/>\n'
    f'  <w:right w:val="double" w:sz="18" w:space="24" w:color="102C57"/>\n'
    f'</w:pgBorders>'
)
section._sectPr.append(pgBorders)
doc.add_paragraph('Hello Cover Page')
doc.add_page_break()
doc.add_paragraph('Page 2 Content')
doc.save('scratch/test_border.docx')
print('Successfully saved scratch/test_border.docx')
