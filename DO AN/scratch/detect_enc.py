import chardet

with open(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md", "rb") as f:
    raw = f.read(10000)
    result = chardet.detect(raw)
    print("Detected encoding:", result)
