for enc in ['utf-8', 'utf-16', 'utf-16-le', 'cp1258', 'latin1', 'utf-8-sig']:
    try:
        with open(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md", "r", encoding=enc) as f:
            t = f.read()
            print(f"Success with {enc}: read {len(t)} chars")
            break
    except Exception as e:
        print(f"Failed with {enc}: {e}")

# Also check bytes around 4513
with open(r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md", "rb") as f:
    raw = f.read()
    print("Total bytes:", len(raw))
    bad = raw[max(0, 4500):min(len(raw), 4530)]
    print("Raw bytes around 4513:", bad)
