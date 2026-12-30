import os
import sys
import shutil
sys.stdout.reconfigure(encoding='utf-8')
import win32com.client
import fitz

src_docx = os.path.abspath('03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx')
temp_docx = os.path.abspath('scratch/temp_for_render.docx')
shutil.copy2(src_docx, temp_docx)

pdf_path = os.path.abspath('scratch/new_cover.pdf')
png_path = os.path.abspath('scratch/new_cover_page.png')

word = win32com.client.DispatchEx("Word.Application")
word.Visible = False
word.DisplayAlerts = 0

try:
    doc = word.Documents.Open(temp_docx, ReadOnly=True)
    # Range=1 (wdExportAllDocument), ta chỉ lấy trang đầu qua fitz
    doc.ExportAsFixedFormat(pdf_path, 17) # 17 = wdExportFormatPDF
    doc.Close(False)
    print("Exported PDF successfully")
except Exception as e:
    print("Error:", e)
finally:
    word.Quit()

if os.path.exists(pdf_path):
    pdf_doc = fitz.open(pdf_path)
    print("Total PDF pages:", len(pdf_doc))
    page0 = pdf_doc.load_page(0)
    pix = page0.get_pixmap(dpi=150)
    pix.save(png_path)
    print(f"Saved cover page image to {png_path}")
    
    # Kiểm tra text trên trang 0
    txt0 = page0.get_text()
    print("--- Page 0 text sample ---")
    print(txt0[:300])
    
    # Kiểm tra xem 'LỜI CẢM ƠN' có nằm ở trang 1 (page index 1, tức trang 2) không
    if len(pdf_doc) > 1:
        txt1 = pdf_doc.load_page(1).get_text()
        print("--- Page 1 text sample ---")
        print(txt1[:200])
        if 'LỜI CẢM ƠN' in txt1:
            print("[PERFECT] 'LỜI CẢM ƠN' nằm chính xác tại TRANG 2! Trang bìa nằm trọn vẹn trong TRANG 1!")
        elif 'LỜI CẢM ƠN' in txt0:
            print("[WARN] 'LỜI CẢM ƠN' bị tràn vào trang 1!")
        else:
            print("[INFO] 'LỜI CẢM ƠN' ở trang khác.")
