import docx
from docx.shared import Pt, RGBColor
import os

doc = docx.Document()
style = doc.styles['Normal']
font = style.font
font.name = 'Arial'
font.size = Pt(12)

# Heading
heading = doc.add_heading('GIẢI THÍCH CHI TIẾT CÁC THUẬT NGỮ VIẾT TẮT - BÀI GIẢI BUỔI 01', level=0)
doc.add_paragraph("Tài liệu này giải thích các thuật ngữ công nghệ một cách cặn kẽ, kèm theo ví dụ thực tế giúp bạn dễ hình dung nhất.\n")

terms = [
    (
        "RDBMS", 
        "Relational Database Management System (Hệ quản trị cơ sở dữ liệu quan hệ)", 
        "Ví dụ dễ hiểu: Tưởng tượng RDBMS giống như một tập hợp các file Excel khổng lồ. Mỗi file (gọi là một bảng) có các cột và hàng rất ngay ngắn. Đặc biệt hơn, các bảng này được 'móc nối' (quan hệ) với nhau. Ví dụ: Bảng 'Khách hàng' nối với Bảng 'Đơn hàng' thông qua Mã khách hàng. MySQL, SQL Server, Oracle là những RDBMS phổ biến."
    ),
    (
        "ACID", 
        "Atomicity, Consistency, Isolation, Durability (Bộ 4 quy tắc vàng của giao dịch)", 
        "Ví dụ dễ hiểu: Hãy nghĩ đến việc bạn chuyển khoản ngân hàng 100k cho bạn bè. \n- A (Nguyên tử): Hoặc là bạn mất 100k và bạn kia nhận được 100k, hoặc là giao dịch bị hủy và không ai mất tiền. Không có chuyện bạn bị trừ 100k nhưng người kia chưa nhận được.\n- C (Nhất quán): Tổng số tiền của cả hai trước và sau khi chuyển khoản không tự nhiên sinh ra hay biến mất.\n- I (Cô lập): Nếu có 10 người cùng lúc chuyển tiền cho bạn kia, hệ thống sẽ xử lý từng người một, không để dòng tiền bị chạy loạn.\n- D (Bền vững): Một khi báo 'Chuyển khoản thành công', dù máy chủ ngân hàng bị cúp điện cháy nổ ngay sau đó, số tiền vẫn sẽ được cập nhật đúng khi máy chủ bật lại."
    ),
    (
        "OLTP", 
        "Online Transaction Processing (Xử lý giao dịch trực tuyến)", 
        "Ví dụ dễ hiểu: Hệ thống máy POS tính tiền tại siêu thị WinMart. OLTP là hệ thống chuyên phục vụ các tác vụ: Thêm, Sửa, Xóa từng dữ liệu nhỏ lẻ một cách cực kỳ nhanh chóng. Một giây có thể có hàng chục ngàn người quẹt thẻ, hệ thống OLTP phải ghi nhận ngay lập tức, không để khách hàng chờ đợi."
    ),
    (
        "OLAP", 
        "Online Analytical Processing (Xử lý phân tích trực tuyến)", 
        "Ví dụ dễ hiểu: Đến cuối tháng, Giám đốc muốn xem báo cáo 'Tổng doanh thu của tất cả siêu thị trong 5 năm qua phân theo từng ngành hàng'. Lúc này, việc lôi từng tờ hóa đơn ra đếm (OLTP) là bất khả thi. Hệ thống OLAP sinh ra để gom nhóm, tính tổng hàng triệu dòng dữ liệu cùng một lúc để trả về báo cáo phân tích khổng lồ."
    ),
    (
        "DW (Data Warehouse)", 
        "Data Warehouse (Kho dữ liệu)", 
        "Ví dụ dễ hiểu: Giống như một Siêu thị lớn. Tất cả hàng hóa (dữ liệu) đưa vào siêu thị đều phải được làm sạch, dán tem nhãn đàng hoàng, và xếp ngay ngắn lên đúng kệ (cấu trúc rõ ràng). Chỉ phục vụ cho việc đọc và lấy ra sử dụng (tạo báo cáo BI). Nhược điểm là việc sắp xếp này tốn rất nhiều công sức và thời gian."
    ),
    (
        "DL (Data Lake)", 
        "Data Lake (Hồ dữ liệu)", 
        "Ví dụ dễ hiểu: Giống như một cái hồ tự nhiên khổng lồ. Bạn có thể đổ bất cứ thứ gì xuống hồ này: văn bản, hình ảnh, video camera, file ghi âm cuộc gọi... mà không cần phải gọt giũa hay dán nhãn trước (Schema-on-Read). Nó chứa dữ liệu thô, chi phí lưu trữ rất rẻ, thích hợp để sau này các Kỹ sư AI dùng 'lưới' lặn xuống vớt lên để huấn luyện máy học."
    ),
    (
        "TPS", 
        "Transactions Per Second (Số giao dịch mỗi giây)", 
        "Ví dụ dễ hiểu: Ví điện tử MoMo có TPS là 10.000, nghĩa là trong đúng 1 giây, hệ thống có thể xử lý thành công 10.000 lượt chuyển tiền của người dùng cùng lúc. Càng nhiều người dùng thì hệ thống càng cần TPS cao để không bị nghẽn (đơ app)."
    ),
    (
        "eKYC", 
        "Electronic Know Your Customer (Định danh khách hàng điện tử)", 
        "Ví dụ dễ hiểu: Thay vì phải mang CMND ra tận quầy ngân hàng gặp nhân viên để mở tài khoản, bạn chỉ cần ở nhà, mở app lên, chụp 2 mặt thẻ CCCD và tự quay mặt mình sang trái sang phải. Trí tuệ nhân tạo sẽ tự động đối chiếu khuôn mặt thật và mặt trên thẻ xem có khớp không. Đó chính là eKYC."
    ),
    (
        "BI", 
        "Business Intelligence (Trí tuệ doanh nghiệp)", 
        "Ví dụ dễ hiểu: Thay vì sếp phải căng mắt đọc hàng chục file Excel dài hàng ngàn dòng, công cụ BI (như Power BI, Tableau) sẽ biến các file Excel đó thành các biểu đồ cột, biểu đồ tròn, Dashboard màu sắc sặc sỡ, có thể click vào để xem chi tiết. Nhờ vậy sếp nhìn vào là biết ngay tháng này lỗ hay lãi."
    ),
    (
        "ML", 
        "Machine Learning (Học máy)", 
        "Ví dụ dễ hiểu: Thay vì viết một đoạn code cứng nhắc là 'nếu thấy con chó thì in ra chữ Chó', bạn cung cấp cho máy tính 10.000 bức ảnh con chó và 10.000 bức ảnh con mèo. Máy tính sẽ 'tự học' đặc điểm (tai, mũi, râu) để khi bạn đưa một bức ảnh mới toanh vào, nó tự đoán được đó là chó hay mèo."
    ),
    (
        "AI", 
        "Artificial Intelligence (Trí tuệ nhân tạo)", 
        "Ví dụ dễ hiểu: Đây là một chiếc ô lớn bao trùm tất cả mọi thứ làm cho máy tính 'có vẻ thông minh' như con người. Học máy (ML) hay robot tự hút bụi trong nhà bạn đều là các sản phẩm của AI."
    ),
    (
        "NLP", 
        "Natural Language Processing (Xử lý ngôn ngữ tự nhiên)", 
        "Ví dụ dễ hiểu: Đây là công nghệ đằng sau các ứng dụng như ChatGPT, Google Dịch hay Siri. Nó dạy cho máy tính cách hiểu tiếng Việt/tiếng Anh, biết cách phân tích ngữ pháp, biết phân biệt câu nói đùa với câu chửi bậy, từ đó có thể trả lời hoặc nói chuyện với con người."
    ),
    (
        "CNN", 
        "Convolutional Neural Network (Mạng nơ-ron tích chập)", 
        "Ví dụ dễ hiểu: Đây là một mô hình toán học (thuật toán) xuất sắc nhất dùng để 'nhìn'. Bất cứ ứng dụng nào có khả năng nhận diện khuôn mặt mở khóa điện thoại, camera đếm xe trên đường, hay AI chẩn đoán ung thư qua phim X-Quang đều đang sử dụng CNN."
    ),
    (
        "GPU", 
        "Graphics Processing Unit (Bộ xử lý đồ họa / Card màn hình)", 
        "Ví dụ dễ hiểu: CPU (chip máy tính thông thường) giống như vài vị Giáo sư Toán học cực kỳ thông minh, có thể giải quyết các bài toán siêu khó. Còn GPU giống như hàng ngàn học sinh lớp 3: chúng giải bài toán đơn giản nhưng có thể làm hàng ngàn phép tính cùng một lúc. Khi dạy AI (Machine Learning), chúng ta cần làm hàng triệu phép tính cộng trừ nhân chia đơn giản cùng lúc, do đó dùng GPU sẽ nhanh hơn CPU hàng chục lần."
    ),
    (
        "OOM", 
        "Out of Memory (Tràn bộ nhớ / Hết RAM)", 
        "Ví dụ dễ hiểu: Giống như việc bạn cố nhét một cục đồ vật 20kg vào một cái túi xách chỉ chứa được 16kg. Cặp sẽ bị rách bục. Khi bạn cố dùng Python để mở một file dữ liệu (CSV) nặng 50GB trên một cái máy tính chỉ có 16GB RAM, máy tính sẽ bị báo lỗi OOM và văng chương trình."
    ),
    (
        "ROI", 
        "Return on Investment (Tỷ suất hoàn vốn)", 
        "Ví dụ dễ hiểu: Bạn bỏ ra 100 triệu để mua phần mềm quản lý cho cửa hàng. Sau một năm, nhờ phần mềm đó mà cửa hàng tiết kiệm được chi phí và tăng doanh thu thêm 150 triệu. ROI của bạn là sinh lời. Nếu dự án Big Data mua server hết 5 tỷ mà sau 2 năm không tạo ra thêm đồng lãi nào, thì ROI bằng 0 hoặc âm."
    )
]

for acronym, full, vi_desc in terms:
    p = doc.add_paragraph()
    
    # Acronym & Full name
    run1 = p.add_run(f"📌 {acronym}")
    run1.bold = True
    run1.font.color.rgb = RGBColor(0, 102, 204) # Blue color for acronym
    run1.font.size = Pt(13)
    
    run2 = p.add_run(f" — {full}\n")
    run2.italic = True
    run2.font.color.rgb = RGBColor(100, 100, 100)
    
    # Description
    run3 = p.add_run(f"{vi_desc}\n")
    
output_path = r"d:\Ai\BD2\baigiai\chuthich_viettat\GiaiThich_ThuatNgu_Buoi1.docx"
doc.save(output_path)
print(f"Generated {output_path}")
