import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
import win32com.client

word_app = None
try:
    word_app = win32com.client.Dispatch("Word.Application")
    word_app.Visible = False
    doc_path = os.path.abspath(r"03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx")
    doc = word_app.Documents.Open(doc_path, ReadOnly=True)
    page_count = doc.ComputeStatistics(2) # 2 = wdStatisticPages
    print(f"Current BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx Page Count: {page_count}")
    doc.Close(False)
except Exception as e:
    print(f"Error checking Word page count: {e}")
finally:
    if word_app:
        word_app.Quit()
