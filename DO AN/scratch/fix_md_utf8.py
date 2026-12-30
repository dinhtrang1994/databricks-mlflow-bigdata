with open(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md", "rb") as f:
    raw = f.read()

# Replace the broken Tr\xe1\xbb## with Tr\xe1\xbb\x85\n\n##
fixed_raw = raw.replace(b'Tr\xe1\xbb##', 'Trễ\n\n##'.encode('utf-8'))

try:
    decoded = fixed_raw.decode('utf-8')
    print("SUCCESS! File fully decodes to UTF-8 without errors. Length:", len(decoded))
    with open(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md", "wb") as f_out:
        f_out.write(fixed_raw)
    print("Fixed file saved successfully.")
except UnicodeDecodeError as e:
    print("Still has error at:", e)
