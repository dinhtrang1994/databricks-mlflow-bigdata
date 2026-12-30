import sys, pypdf
sys.stdout.reconfigure(encoding='utf-8')

reader = pypdf.PdfReader('mau_trinh_bay_tieu_luan.pdf')
full_sample_text = '\n'.join([f'--- TRANG {i+1} ---\n' + p.extract_text() for i, p in enumerate(reader.pages)])

with open('scratch/mau_trinh_bay_full.txt', 'w', encoding='utf-8') as f:
    f.write(full_sample_text)

print('Extracted full sample text, length:', len(full_sample_text))
print('Trang 1 và 2 mẫu:')
print(full_sample_text[:1500])

