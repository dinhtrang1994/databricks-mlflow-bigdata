import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

qmd_path = r"d:\Ai\BD2\DO AN\04_Tai_Lieu_QMD\Do_An_BigData_Late_Delivery.qmd"

with open(qmd_path, "r", encoding="utf-8") as f:
    text = f.read()

old_51_qmd = """*   **Quy mô thất thoát thực tế trước khi áp dụng mô hình:** Với quy mô 500.000 đơn hàng xuất khẩu hàng năm, tỷ lệ trễ hạn thực tế ghi nhận mức 57,8% (tương đương khoảng 289.000 lô hàng bị chậm trễ tiến độ). Trong các hợp đồng phân phối B2B với các đối tác bán lẻ quốc tế (Best Buy, Amazon, Thế Giới Di Động), điều khoản phạt vi phạm cam kết SLA thường dao động từ 5% đến 10% giá trị hợp đồng, kết hợp chi phí lưu kho phát sinh và đàm phán giải cứu đơn hàng trung bình từ $300 đến $800 USD cho mỗi đơn hàng bị trễ. Tổng thiệt hại kinh tế và tiền phạt SLA ước tính lên tới **hơn 86 triệu USD mỗi năm** đối với chuỗi phân phối toàn cầu.
*   **Hiệu quả kinh tế kỳ vọng sau khi triển khai hệ thống:** Mô hình Random Forest phân tán trên Databricks đạt ROC-AUC = 0.8873 và Accuracy = 80.68%, cho phép hệ thống phát hiện chính xác hơn 80% các đơn hàng có nguy cơ trễ hạn ngay từ thời điểm tạo vận đơn tại cửa kho xưởng. Kết hợp với 3 chiến lược hành động tác nghiệp (phân luồng Air Priority cho đơn hàng giá trị cao, thông báo trước 48h để đối tác điều tiết kho đệm miễn trừ phạt SLA, và tái bố trí kho đệm khu vực), hệ thống giúp cắt giảm từ 25% đến 35% tỷ lệ đơn giao trễ. Tổng số tiền tiết kiệm và bảo toàn dòng tiền ước tính đạt từ **21,5 triệu đến 30,1 triệu USD mỗi năm**, đồng thời bảo vệ trọn vẹn uy tín thương hiệu trong các đợt phát hành sản phẩm Flagship toàn cầu."""

new_51_qmd = """*   **Thiệt hại tài chính khổng lồ khi duy trì cơ chế quản trị truyền thống:**  
    Với sản lượng xuất khẩu bình quân hơn 150 triệu thiết bị mỗi năm và tỷ lệ trễ hạn ở phương thức vận chuyển đường biển lên đến 68,12%, Samsung phải đối mặt với các khoản phạt hợp đồng cam kết chất lượng dịch vụ (SLA) từ các nhà mạng viễn thông quốc tế và chuỗi bán lẻ (Best Buy, Amazon) dao động từ 5% đến 10% giá trị hợp đồng cho mỗi tuần chậm trễ, tương đương thiệt hại hàng chục triệu USD mỗi quý cùng nguy cơ sụt giảm nghiêm trọng uy tín thương hiệu trong các đợt mở bán Flagship toàn cầu.

*   **Hiệu quả kinh tế kỳ vọng sau khi triển khai hệ thống:**  
    Mô hình Random Forest phân tán trên Databricks đạt ROC-AUC = 0.8873 và Accuracy = 80.68%, cho phép hệ thống phát hiện chính xác hơn 80% các đơn hàng có nguy cơ trễ hạn ngay từ thời điểm tạo vận đơn tại cửa kho xưởng. Kết hợp với 3 chiến lược hành động tác nghiệp (phân luồng Air Priority cho đơn hàng giá trị cao, thông báo trước 48h để đối tác điều tiết kho đệm miễn trừ phạt SLA, và tái bố trí kho đệm khu vực), hệ thống giúp cắt giảm từ 25% đến 35% tỷ lệ đơn giao trễ. Tổng số tiền tiết kiệm và bảo toàn dòng tiền ước tính đạt từ **21,5 triệu đến 30,1 triệu USD mỗi năm**, đồng thời bảo vệ trọn vẹn uy tín thương hiệu trong các đợt phát hành sản phẩm Flagship toàn cầu."""

norm_text = text.replace("\r\n", "\n")
norm_old = old_51_qmd.replace("\r\n", "\n")
norm_new = new_51_qmd.replace("\r\n", "\n")

if norm_old in norm_text:
    norm_text = norm_text.replace(norm_old, norm_new)
    with open(qmd_path, "w", encoding="utf-8") as f:
        f.write(norm_text)
    print("Updated Section 5.1 in QMD successfully.")
else:
    print("Could not find pattern in QMD.")
