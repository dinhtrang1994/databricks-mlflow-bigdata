import zipfile
import os

zips = [
    r'd:\Ai\BD2\baigiai\Chap03-Big Data Ingestion-20260827T150953Z-1-001.zip',
    r'd:\Ai\BD2\baigiai\Chap04-Big Data Storage-20260827T150957Z-1-001.zip',
    r'd:\Ai\BD2\baigiai\Chap05 - Bigdata analytics-20260827T151002Z-1-001.zip'
]

extract_base = r'd:\Ai\BD2\baigiai\extracted_zips'
os.makedirs(extract_base, exist_ok=True)

with open(r'd:\Ai\BD2\baigiai\zip_contents.txt', 'w', encoding='utf-8') as out_f:
    for z in zips:
        out_f.write('='*60 + '\n')
        out_f.write(f'ZIP: {os.path.basename(z)}\n')
        with zipfile.ZipFile(z, 'r') as zip_ref:
            zip_ref.extractall(extract_base)
            for info in zip_ref.infolist():
                out_f.write(f'  {info.filename} ({info.file_size} bytes)\n')

print("Extraction and listing complete.")
