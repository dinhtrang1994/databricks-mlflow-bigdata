import os
import sys
sys.stdout.reconfigure(encoding='utf-8')
import win32com.client
import fitz

docx_path = os.path.abspath('03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx')
pdf_path = os.path.abspath('scratch/temp_cover.pdf')
png_path = os.path.abspath('scratch/cover_page_current.png')

word = win32com.client.DispatchEx("Word.Application")
word.Visible = False
word.DisplayAlerts = 0

try:
    doc = word.Documents.Open(docx_path, ReadOnly=True)
    # wdExportFormatPDF = 17
    doc.ExportAsFixedFormat(pdf_path, 17, Range=1, From=1, To=1) # Trang 1
    doc.Close(False)
    print("Exported PDF page 1 successfully")
except Exception as e:
    print("Error exporting PDF:", e)
finally:
    word.Quit()

if os.path.exists(pdf_path):
    pdf_doc = fitz.open(pdf_path)
    page = pdf_doc.load_page(0)
    pix = page.get_pixmap(dpi=150)
    pix.save(png_path)
    print(f"Saved cover image to {png_path}")
