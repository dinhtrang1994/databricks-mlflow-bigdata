import docx
from docx.shared import Pt, RGBColor
import os

doc = docx.Document()
style = doc.styles['Normal']
font = style.font
font.name = 'Arial'
font.size = Pt(11)

doc.add_heading('BÀI GIẢI BÀI TẬP BUỔI 01', level=0)

answers = [
    ("Câu 1: Phân biệt khái niệm dữ liệu cấu trúc, bán cấu trúc, phi cấu trúc (Ví dụ Shopee)",
     "- Dữ liệu có cấu trúc (Structured): Dữ liệu được tổ chức theo bảng, dòng và cột rõ ràng. VD: Dữ liệu giao dịch đơn hàng (Mã đơn, User ID, Tổng tiền, Ngày mua) được lưu trong CSDL quan hệ.\n"
     "- Dữ liệu bán cấu trúc (Semi-structured): Dữ liệu có cấu trúc nhưng không cố định dạng bảng (có tags/keys). VD: File JSON lưu log sự kiện click chuột của người dùng trên app Shopee, hoặc thông tin cấu hình kỹ thuật của các mặt hàng khác nhau.\n"
     "- Dữ liệu phi cấu trúc (Unstructured): Dữ liệu không có định dạng cụ thể, khó truy vấn trực tiếp. VD: Hình ảnh sản phẩm, bình luận đánh giá dạng text của khách hàng, video review sản phẩm."),
    
    ("Câu 2: Tại sao Velocity tạo thách thức lớn đối với RDBMS?",
     "RDBMS đảm bảo tính toàn vẹn dữ liệu (ACID) thông qua cơ chế khóa (Locking) và ghi nhật ký giao dịch (Transaction Logs). Khi đối mặt với luồng dữ liệu tốc độ cao (Velocity), hệ thống phải liên tục khóa các bản ghi để cập nhật, đồng thời phải cập nhật lại các chỉ mục (Index) mỗi khi có dòng mới chèn vào. Việc này tạo ra nút thắt cổ chai (bottleneck) ở Disk I/O khiến RDBMS bị nghẽn mạch."),
    
    ("Câu 3: So sánh RDBMS (OLTP) và Data Warehouse (OLAP)",
     "- RDBMS (OLTP): Thiết kế tối ưu cho xử lý giao dịch hàng ngày (Insert/Update/Delete rất nhanh). Phục vụ cho hệ thống vận hành. Đối tượng: Ứng dụng web/app, nhân viên nghiệp vụ, khách hàng.\n"
     "- Data Warehouse (OLAP): Thiết kế tối ưu cho các truy vấn phân tích, tổng hợp dữ liệu cực lớn (Select). Phục vụ cho mục đích báo cáo, ra quyết định. Đối tượng: Data Analyst, BI, Ban giám đốc (C-Level)."),
    
    ("Câu 4: Schema-on-Write vs Schema-on-Read",
     "- Schema-on-Write (Data Warehouse): Dữ liệu bắt buộc phải được chuyển đổi (ETL) để khớp với cấu trúc bảng (schema) trước khi được ghi vào kho. Do đó, tốc độ nạp dữ liệu ban đầu (ingestion) chậm hơn.\n"
     "- Schema-on-Read (Data Lake): Dữ liệu thô cứ đổ trực tiếp vào hồ mà không cần quan tâm định dạng. Schema chỉ được áp dụng khi người dùng lấy ra (đọc) để phân tích. Do đó, tốc độ nạp dữ liệu cực kỳ nhanh."),
    
    ("Câu 5: Đặc trưng cốt lõi 3V qua ví dụ MoMo",
     "- Volume (Thể tích): Hàng triệu người dùng thực hiện hàng chục triệu giao dịch mỗi ngày, dữ liệu phình to thành hàng trăm Terabyte/Petabyte.\n"
     "- Velocity (Tốc độ): Xử lý thanh toán trong thời gian thực, hàng ngàn TPS (Transaction Per Second) không độ trễ.\n"
     "- Variety (Đa dạng): Có nhiều loại dữ liệu: Giao dịch tài chính (cấu trúc), Log truy cập app (bán cấu trúc), Hình ảnh khuôn mặt eKYC (phi cấu trúc)."),
    
    ("Câu 6: Data Lake có thay thế Data Warehouse không?",
     "Sai. Data Lake là nơi lưu trữ dữ liệu thô mọi định dạng, phù hợp cho Data Scientist làm Machine Learning, AI. Nhưng Data Warehouse vẫn không thể thiếu trong việc phục vụ các báo cáo BI chuẩn hóa, cần độ tin cậy và tốc độ truy vấn cao (OLAP). Doanh nghiệp hiện đại thường kết hợp cả hai thành kiến trúc Data Lakehouse thay vì loại bỏ nhau."),
    
    ("Câu 7: Thực hành đọc dữ liệu GDP",
     "df = pd.read_csv(url)\n"
     "df.head()\n"
     "print(f\"Số dòng: {df.shape[0]}, Số cột: {df.shape[1]}\")"),
    
    ("Câu 8: Lọc và tính GDP Việt Nam",
     "mean_gdp = df_vn['Value'].mean()"),
    
    ("Câu 9: Đếm quốc gia và kiểm tra Null",
     "num_countries = df['Country Name'].nunique()\n"
     "null_summary = df.isnull().sum()"),
    
    ("Câu 10: Vẽ biểu đồ",
     "plt.plot(df_vn_trend['Year'], df_vn_trend['Value'], marker='o', color='blue', label='GDP Vietnam')\n"
     "plt.savefig('../output/figures/vietnam_gdp.png')"),
    
    ("Câu 11: Nhận xét xu hướng và lý do",
     "Xu hướng tăng trưởng GDP là tăng liên tục theo thời gian, tăng mạnh từ năm 2000. Dữ liệu này thu thập hàng năm, tốc độ sinh ra dữ liệu rất chậm (1 dòng/năm/quốc gia), không có tính tức thời (real-time). Do đó, nó không đạt tiêu chí Velocity của Big Data mà chỉ là dữ liệu phân tích thống kê (OLAP)."),
    
    ("Câu 12: Tình huống Bách Hóa Xanh (Dữ liệu hóa đơn)",
     "Đề xuất sử dụng Data Warehouse (hoặc có thể RDBMS được cấu hình tốt nếu data vừa phải). Vì dữ liệu hóa đơn có cấu trúc rõ ràng, nhu cầu phân tích theo tháng/quý/hành vi tiêu dùng cần truy vấn gộp (OLAP). DW tối ưu hóa tốt cho việc lưu trữ chuẩn hóa và truy vấn nhanh phục vụ báo cáo BI."),
    
    ("Câu 13: Tình huống Bách Hóa Xanh (Camera giám sát)",
     "Variety tăng vọt do bổ sung dữ liệu video, hình ảnh (phi cấu trúc). Velocity tăng vọt do yêu cầu xử lý luồng (streaming) nhận diện khuôn mặt tức thời. Data Warehouse không thể lưu video/ảnh thô hiệu quả, kiến trúc đề xuất cần chuyển sang Data Lake (lưu trữ video thô) kết hợp với công nghệ Streaming (vd: Kafka/Spark) để xử lý thời gian thực."),
    
    ("Câu 14: Trade-off Consistency vs Flexibility",
     "- Data Warehouse thiên về Consistency (nhất quán): Dữ liệu sạch, chất lượng cao, dễ quản trị, nhưng cứng nhắc và khó mở rộng Schema (Flexibility thấp).\n"
     "- Data Lake thiên về Flexibility (linh hoạt): Lưu mọi loại dữ liệu, không rào cản, nhưng dễ mất kiểm soát về chất lượng và định dạng (Consistency thấp)."),
    
    ("Câu 15: Data Swamp là gì?",
     "Data Swamp (Đầm lầy dữ liệu) là Data Lake không được quản lý tốt, dữ liệu bị đổ vào vô tội vạ mà thiếu hệ thống thẻ thông tin (Metadata) và Data Governance. \n"
     "Nguyên nhân: Không lập danh mục dữ liệu (Data Catalog), không quy hoạch vòng đời dữ liệu.\n"
     "Ngăn ngừa: Thiết lập chặt chẽ Data Governance ngay từ đầu, yêu cầu cung cấp metadata khi nạp dữ liệu."),
    
    ("Câu 16: Tình huống Fintech",
     "Data Warehouse không phù hợp vì nó không thể lưu trữ và phân tích trực tiếp dữ liệu âm thanh cuộc gọi hay văn bản mạng xã hội (phi cấu trúc). Data Lake là giải pháp hoàn hảo vì nó cho phép lưu trữ mọi định dạng (audio, text, csv) với chi phí rẻ, tạo nguồn nguyên liệu cho các thuật toán Machine Learning xử lý tự nhiên (NLP) sau này."),
    
    ("Câu 17: Chi phí xử lý Variety",
     "Dữ liệu phi cấu trúc (hình ảnh, video, âm thanh) không có quy tắc định sẵn nên máy tính không thể truy vấn SQL. Cần phải sử dụng các mô hình Deep Learning (vd: CNN cho ảnh, NLP cho text) để trích xuất đặc trưng (feature extraction). Việc này tiêu tốn sức mạnh tính toán khổng lồ (GPU/TPU) và chi phí lưu trữ/nhân sự AI rất đắt đỏ so với dữ liệu dạng bảng."),
    
    ("Câu 18: Kỹ thuật chunksize",
     "Bộ nhớ RAM trên máy tính là có hạn (VD: 16GB). Khi tải file CSV hàng chục GB, nếu nạp toàn bộ vào RAM, hệ thống sẽ tràn bộ nhớ (OOM) và crash. Sử dụng `chunksize=10000` giúp Pandas chỉ đọc và đưa 10000 dòng vào RAM mỗi chu kỳ, xử lý xong sẽ giải phóng RAM và nạp tiếp. Nhờ vậy, có thể xử lý file khổng lồ với cấu hình RAM nhỏ."),
    
    ("Câu 19: Thuyết phục CFO",
     "Thưa CFO, Data Lake đem lại 2 giá trị dài hạn sau mà DW không có:\n"
     "1. Khai phá Insight từ dữ liệu phi cấu trúc: Đọc các bình luận text, đánh giá app, hình ảnh để nắm bắt sentiment khách hàng, từ đó cải tiến sản phẩm.\n"
     "2. Xây dựng mô hình Dự báo (AI/ML): DW chỉ nhìn được dữ liệu quá khứ, còn Data Lake cung cấp dữ liệu thô khổng lồ để huấn luyện AI dự báo (churn prediction, demand forecasting) trong tương lai."),
    
    ("Câu 20: Đánh giá tính khả thi cho SME",
     "Không khả thi. Hệ sinh thái Big Data (Hadoop, Data Lake) yêu cầu chi phí hạ tầng (server, cloud storage) lớn và đội ngũ Data Engineer chuyên môn cao để vận hành, rất tốn kém. Với dưới 100,000 dòng dữ liệu, một database (PostgreSQL/MySQL) bình thường hoặc một hệ thống Cloud đơn giản hoàn toàn đáp ứng được với tốc độ cực nhanh (ROI cao hơn hẳn).")
]

for title, content in answers:
    doc.add_heading(title, level=1)
    
    if "df = pd.read_csv" in content or "plt.plot" in content or "mean_gdp =" in content or "num_countries =" in content:
        # Code block
        p = doc.add_paragraph(content)
        for run in p.runs:
            run.font.name = 'Courier New'
    else:
        doc.add_paragraph(content)

output_path = r"d:\Ai\BD2\baitapvenha\baigiai_session_01.docx"
doc.save(output_path)
print(f"Generated {output_path}")

