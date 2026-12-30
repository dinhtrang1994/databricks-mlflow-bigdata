import docx
from docx.shared import Pt
import os

doc = docx.Document()
style = doc.styles['Normal']
font = style.font
font.name = 'Arial'
font.size = Pt(12)

doc.add_heading('CHÚ THÍCH CÁC THUẬT NGỮ VIẾT TẮT - BÀI GIẢI BUỔI 01', level=0)

terms = [
    ("RDBMS", "Relational Database Management System", "Hệ quản trị cơ sở dữ liệu quan hệ. Là hệ thống lưu trữ dữ liệu dưới dạng các bảng có liên kết với nhau, như MySQL, SQL Server."),
    ("ACID", "Atomicity, Consistency, Isolation, Durability", "Tính nguyên tử, nhất quán, cô lập, bền vững. Đây là 4 tính chất quan trọng để đảm bảo một giao dịch (transaction) trong cơ sở dữ liệu diễn ra an toàn và không bị lỗi toàn vẹn dữ liệu."),
    ("OLTP", "Online Transaction Processing", "Xử lý giao dịch trực tuyến. Là hệ thống được thiết kế tối ưu hóa cho việc xử lý các giao dịch hằng ngày diễn ra liên tục, ví dụ như hệ thống thanh toán đơn hàng."),
    ("OLAP", "Online Analytical Processing", "Xử lý phân tích trực tuyến. Là hệ thống thiết kế tối ưu cho việc truy vấn và phân tích một lượng lớn dữ liệu lịch sử để tạo báo cáo kinh doanh."),
    ("ETL", "Extract, Transform, Load", "Trích xuất, Chuyển đổi, Nạp. Là quy trình gom dữ liệu từ nhiều nguồn khác nhau, chuẩn hóa/làm sạch (chuyển đổi) và sau đó lưu vào kho dữ liệu trung tâm."),
    ("DW (Data Warehouse)", "Data Warehouse", "Kho dữ liệu. Hệ thống lưu trữ dữ liệu khổng lồ nhưng đã được làm sạch và có cấu trúc rõ ràng, chuyên phục vụ cho các hệ thống OLAP và BI."),
    ("DL (Data Lake)", "Data Lake", "Hồ dữ liệu. Hệ thống lưu trữ dữ liệu với quy mô siêu lớn, chứa mọi loại dữ liệu thô (có cấu trúc, bán cấu trúc, phi cấu trúc) chưa cần qua xử lý trước khi lưu."),
    ("TPS", "Transactions Per Second", "Số lượng giao dịch mỗi giây. Thước đo dùng để đánh giá tốc độ xử lý hoặc khả năng chịu tải của hệ thống."),
    ("eKYC", "Electronic Know Your Customer", "Định danh khách hàng điện tử. Công nghệ xác thực danh tính khách hàng qua mạng bằng hình ảnh khuôn mặt, quét CMND/CCCD mà không cần gặp mặt."),
    ("BI", "Business Intelligence", "Trí tuệ doanh nghiệp / Phân tích kinh doanh. Quá trình và các công cụ giúp phân tích dữ liệu nội bộ để ra quyết định quản trị tốt hơn."),
    ("AI", "Artificial Intelligence", "Trí tuệ nhân tạo. Ngành khoa học máy tính chuyên tạo ra các hệ thống có khả năng mô phỏng trí thông minh con người."),
    ("ML", "Machine Learning", "Học máy. Là một nhánh của AI, cho phép máy tính tự học từ dữ liệu để đưa ra dự đoán hoặc quyết định mà không cần lập trình cụ thể cho tác vụ đó."),
    ("NLP", "Natural Language Processing", "Xử lý ngôn ngữ tự nhiên. Nhánh của AI giúp máy tính đọc, hiểu và xử lý ngôn ngữ, văn bản, tiếng nói của con người."),
    ("CNN", "Convolutional Neural Network", "Mạng nơ-ron tích chập. Một kiến trúc học sâu (Deep Learning) mạnh mẽ nhất chuyên dùng để xử lý và nhận diện hình ảnh, video."),
    ("GPU", "Graphics Processing Unit", "Bộ xử lý đồ họa. Phần cứng chuyên dụng có hàng ngàn lõi xử lý song song, rất hiệu quả khi dùng để huấn luyện mô hình AI/ML."),
    ("TPU", "Tensor Processing Unit", "Bộ xử lý Tensor. Một loại chip tùy chỉnh do Google phát triển, tối ưu hóa cực nhanh cho các tính toán của mạng nơ-ron nhân tạo (AI)."),
    ("CSV", "Comma-Separated Values", "Tệp giá trị phân cách bằng dấu phẩy. Định dạng văn bản đơn giản phổ biến nhất để lưu trữ dữ liệu dạng bảng."),
    ("OOM", "Out of Memory", "Tràn bộ nhớ / Hết RAM. Lỗi xảy ra khi ứng dụng hoặc đoạn code yêu cầu nhiều bộ nhớ RAM hơn mức máy tính đang có."),
    ("ROI", "Return on Investment", "Tỷ suất hoàn vốn / Lợi tức đầu tư. Chỉ số đo lường mức độ sinh lời của một khoản đầu tư công nghệ so với chi phí bỏ ra."),
    ("CFO", "Chief Financial Officer", "Giám đốc tài chính. Người quản lý toàn bộ các khía cạnh tài chính của một doanh nghiệp."),
    ("SME", "Small and Medium-sized Enterprises", "Doanh nghiệp vừa và nhỏ.")
]

for acronym, full, vi_desc in terms:
    p = doc.add_paragraph()
    p.add_run(f"• {acronym}: ").bold = True
    p.add_run(f"{full}\n").italic = True
    p.add_run(f"  {vi_desc}")

output_path = r"d:\Ai\BD2\baigiai\chuthich_viettat\GiaiThich_ThuatNgu_Buoi1.docx"
doc.save(output_path)
print(f"Generated {output_path}")

