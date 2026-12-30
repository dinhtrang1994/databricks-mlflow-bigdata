import docx
from docx.shared import Pt, RGBColor
import os

output_dir = r"d:\Ai\BD2\baigiai\chuthich_viettat"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

doc = docx.Document()
style = doc.styles['Normal']
font = style.font
font.name = 'Arial'
font.size = Pt(12)

doc.add_heading('TỔNG HỢP GIẢI THÍCH CHI TIẾT CÁC THUẬT NGỮ VIẾT TẮT (BUỔI 1 - 5)', level=0)
doc.add_paragraph("Tài liệu này tổng hợp và giải thích toàn bộ các thuật ngữ công nghệ trong môn học một cách cặn kẽ, kèm theo ví dụ thực tế giúp bạn dễ hình dung nhất.\n")

session1_terms = [
    ("RDBMS", "Relational Database Management System (Hệ quản trị cơ sở dữ liệu quan hệ)", "Ví dụ dễ hiểu: Tưởng tượng RDBMS giống như một tập hợp các file Excel khổng lồ. Mỗi file (gọi là một bảng) có các cột và hàng rất ngay ngắn. Đặc biệt hơn, các bảng này được 'móc nối' (quan hệ) với nhau. Ví dụ: Bảng 'Khách hàng' nối với Bảng 'Đơn hàng' thông qua Mã khách hàng. MySQL, SQL Server, Oracle là những RDBMS phổ biến."),
    ("ACID", "Atomicity, Consistency, Isolation, Durability (Bộ 4 quy tắc vàng của giao dịch)", "Ví dụ dễ hiểu: Hãy nghĩ đến việc bạn chuyển khoản ngân hàng 100k cho bạn bè. \n- A (Nguyên tử): Hoặc là bạn mất 100k và bạn kia nhận được 100k, hoặc là giao dịch bị hủy và không ai mất tiền. Không có chuyện bạn bị trừ 100k nhưng người kia chưa nhận được.\n- C (Nhất quán): Tổng số tiền của cả hai trước và sau khi chuyển khoản không tự nhiên sinh ra hay biến mất.\n- I (Cô lập): Nếu có 10 người cùng lúc chuyển tiền cho bạn kia, hệ thống sẽ xử lý từng người một, không để dòng tiền bị chạy loạn.\n- D (Bền vững): Một khi báo 'Chuyển khoản thành công', dù máy chủ ngân hàng bị cúp điện cháy nổ ngay sau đó, số tiền vẫn sẽ được cập nhật đúng khi máy chủ bật lại."),
    ("OLTP", "Online Transaction Processing (Xử lý giao dịch trực tuyến)", "Ví dụ dễ hiểu: Hệ thống máy POS tính tiền tại siêu thị WinMart. OLTP là hệ thống chuyên phục vụ các tác vụ: Thêm, Sửa, Xóa từng dữ liệu nhỏ lẻ một cách cực kỳ nhanh chóng. Một giây có thể có hàng chục ngàn người quẹt thẻ, hệ thống OLTP phải ghi nhận ngay lập tức, không để khách hàng chờ đợi."),
    ("OLAP", "Online Analytical Processing (Xử lý phân tích trực tuyến)", "Ví dụ dễ hiểu: Đến cuối tháng, Giám đốc muốn xem báo cáo 'Tổng doanh thu của tất cả siêu thị trong 5 năm qua phân theo từng ngành hàng'. Lúc này, việc lôi từng tờ hóa đơn ra đếm (OLTP) là bất khả thi. Hệ thống OLAP sinh ra để gom nhóm, tính tổng hàng triệu dòng dữ liệu cùng một lúc để trả về báo cáo phân tích khổng lồ."),
    ("DW (Data Warehouse)", "Data Warehouse (Kho dữ liệu)", "Ví dụ dễ hiểu: Giống như một Siêu thị lớn. Tất cả hàng hóa (dữ liệu) đưa vào siêu thị đều phải được làm sạch, dán tem nhãn đàng hoàng, và xếp ngay ngắn lên đúng kệ (cấu trúc rõ ràng). Chỉ phục vụ cho việc đọc và lấy ra sử dụng (tạo báo cáo BI). Nhược điểm là việc sắp xếp này tốn rất nhiều công sức và thời gian."),
    ("DL (Data Lake)", "Data Lake (Hồ dữ liệu)", "Ví dụ dễ hiểu: Giống như một cái hồ tự nhiên khổng lồ. Bạn có thể đổ bất cứ thứ gì xuống hồ này: văn bản, hình ảnh, video camera, file ghi âm cuộc gọi... mà không cần phải gọt giũa hay dán nhãn trước (Schema-on-Read). Nó chứa dữ liệu thô, chi phí lưu trữ rất rẻ, thích hợp để sau này các Kỹ sư AI dùng 'lưới' lặn xuống vớt lên để huấn luyện máy học."),
    ("TPS", "Transactions Per Second (Số giao dịch mỗi giây)", "Ví dụ dễ hiểu: Ví điện tử MoMo có TPS là 10.000, nghĩa là trong đúng 1 giây, hệ thống có thể xử lý thành công 10.000 lượt chuyển tiền của người dùng cùng lúc. Càng nhiều người dùng thì hệ thống càng cần TPS cao để không bị nghẽn (đơ app)."),
    ("eKYC", "Electronic Know Your Customer (Định danh khách hàng điện tử)", "Ví dụ dễ hiểu: Thay vì phải mang CMND ra tận quầy ngân hàng gặp nhân viên để mở tài khoản, bạn chỉ cần ở nhà, mở app lên, chụp 2 mặt thẻ CCCD và tự quay mặt mình sang trái sang phải. Trí tuệ nhân tạo sẽ tự động đối chiếu khuôn mặt thật và mặt trên thẻ xem có khớp không. Đó chính là eKYC."),
    ("BI", "Business Intelligence (Trí tuệ doanh nghiệp)", "Ví dụ dễ hiểu: Thay vì sếp phải căng mắt đọc hàng chục file Excel dài hàng ngàn dòng, công cụ BI (như Power BI, Tableau) sẽ biến các file Excel đó thành các biểu đồ cột, biểu đồ tròn, Dashboard màu sắc sặc sỡ, có thể click vào để xem chi tiết. Nhờ vậy sếp nhìn vào là biết ngay tháng này lỗ hay lãi."),
    ("ML", "Machine Learning (Học máy)", "Ví dụ dễ hiểu: Thay vì viết một đoạn code cứng nhắc là 'nếu thấy con chó thì in ra chữ Chó', bạn cung cấp cho máy tính 10.000 bức ảnh con chó và 10.000 bức ảnh con mèo. Máy tính sẽ 'tự học' đặc điểm (tai, mũi, râu) để khi bạn đưa một bức ảnh mới toanh vào, nó tự đoán được đó là chó hay mèo."),
    ("AI", "Artificial Intelligence (Trí tuệ nhân tạo)", "Ví dụ dễ hiểu: Đây là một chiếc ô lớn bao trùm tất cả mọi thứ làm cho máy tính 'có vẻ thông minh' như con người. Học máy (ML) hay robot tự hút bụi trong nhà bạn đều là các sản phẩm của AI."),
    ("NLP", "Natural Language Processing (Xử lý ngôn ngữ tự nhiên)", "Ví dụ dễ hiểu: Đây là công nghệ đằng sau các ứng dụng như ChatGPT, Google Dịch hay Siri. Nó dạy cho máy tính cách hiểu tiếng Việt/tiếng Anh, biết cách phân tích ngữ pháp, biết phân biệt câu nói đùa với câu chửi bậy, từ đó có thể trả lời hoặc nói chuyện với con người."),
    ("CNN", "Convolutional Neural Network (Mạng nơ-ron tích chập)", "Ví dụ dễ hiểu: Đây là một mô hình toán học (thuật toán) xuất sắc nhất dùng để 'nhìn'. Bất cứ ứng dụng nào có khả năng nhận diện khuôn mặt mở khóa điện thoại, camera đếm xe trên đường, hay AI chẩn đoán ung thư qua phim X-Quang đều đang sử dụng CNN."),
    ("GPU", "Graphics Processing Unit (Bộ xử lý đồ họa / Card màn hình)", "Ví dụ dễ hiểu: CPU (chip máy tính thông thường) giống như vài vị Giáo sư Toán học cực kỳ thông minh, có thể giải quyết các bài toán siêu khó. Còn GPU giống như hàng ngàn học sinh lớp 3: chúng giải bài toán đơn giản nhưng có thể làm hàng ngàn phép tính cùng một lúc. Khi dạy AI (Machine Learning), chúng ta cần làm hàng triệu phép tính cộng trừ nhân chia đơn giản cùng lúc, do đó dùng GPU sẽ nhanh hơn CPU hàng chục lần."),
    ("OOM", "Out of Memory (Tràn bộ nhớ / Hết RAM)", "Ví dụ dễ hiểu: Giống như việc bạn cố nhét một cục đồ vật 20kg vào một cái túi xách chỉ chứa được 16kg. Cặp sẽ bị rách bục. Khi bạn cố dùng Python để mở một file dữ liệu (CSV) nặng 50GB trên một cái máy tính chỉ có 16GB RAM, máy tính sẽ bị báo lỗi OOM và văng chương trình."),
    ("ROI", "Return on Investment (Tỷ suất hoàn vốn)", "Ví dụ dễ hiểu: Bạn bỏ ra 100 triệu để mua phần mềm quản lý cho cửa hàng. Sau một năm, nhờ phần mềm đó mà cửa hàng tiết kiệm được chi phí và tăng doanh thu thêm 150 triệu. ROI của bạn là sinh lời. Nếu dự án Big Data mua server hết 5 tỷ mà sau 2 năm không tạo ra thêm đồng lãi nào, thì ROI bằng 0 hoặc âm.")
]

session2_terms = [
    ("On-premise", "Máy chủ tại chỗ", "Ví dụ dễ hiểu: Giống như việc bạn mua mảnh đất, tự xây một căn nhà kiên cố và tự sắm sửa nội thất. Bạn có toàn quyền sở hữu, cực kỳ an toàn vì chìa khóa trong tay bạn, nhưng tốn một cục tiền rất lớn lúc đầu và muốn nới rộng nhà sau này cũng rất tốn kém và mệt mỏi."),
    ("Public Cloud", "Đám mây công cộng", "Ví dụ dễ hiểu: Giống như bạn đi thuê khách sạn cao cấp dài hạn. Bạn chỉ cần xách vali vào ở, dùng bao nhiêu ngày thì trả tiền bấy nhiêu (pay-as-you-go). Khách sạn lo điện nước, dọn dẹp, nếu muốn thuê thêm 10 phòng nữa trong 1 ngày cho bạn bè đến ở cũng có ngay lập tức. Đổi lại, đồ đạc của bạn bị người khác (chủ khách sạn) giữ hộ nên hơi lo ngại về bảo mật."),
    ("Edge Computing", "Tính toán biên", "Ví dụ dễ hiểu: Giống như việc ông trưởng thôn tự quyết định giải quyết mâu thuẫn nhỏ trong làng ngay lập tức thay vì phải bắt xe đò lên tận trung ương (Cloud) để báo cáo rồi ngồi chờ lệnh gửi về. Nó giúp giải quyết vấn đề cực kỳ nhanh tại chỗ (độ trễ bằng 0)."),
    ("IoT", "Internet of Things (Internet vạn vật)", "Ví dụ dễ hiểu: Tủ lạnh nhà bạn tự biết hết sữa rồi báo tin nhắn vào điện thoại bạn, hoặc bóng đèn tự tắt khi bạn đi ngủ. Bất cứ đồ vật nào quanh ta có thể gắn chip kết nối internet và truyền dữ liệu đi đều là IoT."),
    ("MVP", "Minimum Viable Product (Sản phẩm khả thi tối thiểu)", "Ví dụ dễ hiểu: Thay vì giam mình 3 năm để chế tạo một chiếc ô tô hoàn chỉnh rồi lỡ làm xong không ai thèm mua, bạn hãy chế tạo một chiếc ván trượt trong 1 tuần (có chức năng cốt lõi là di chuyển) để xem khách hàng có thích ý tưởng trượt đi không đã. Đó chính là MVP."),
    ("SaaS", "Software as a Service (Phần mềm dạng dịch vụ)", "Ví dụ dễ hiểu: Giống như thay vì phải ra tiệm mua đĩa game về cài cực khổ và sợ hỏng máy, bạn chỉ cần lên website chơi game online, trả tiền hàng tháng. Google Docs, Gmail, Netflix chính là các SaaS.")
]

session3_terms = [
    ("HDFS", "Hadoop Distributed File System (Hệ thống lưu trữ phân tán Hadoop)", "Ví dụ dễ hiểu: Bạn có 1 file phim nặng 1000GB mà ổ cứng máy bạn chỉ chứa được 500GB. HDFS sẽ tự động 'chặt' file phim đó ra thành hàng trăm khúc nhỏ rồi rải cho 10 cái máy tính khác nhau trong mạng giữ giùm. Khi cần xem, nó tự động gom các khúc đó lại trong tích tắc."),
    ("YARN", "Yet Another Resource Negotiator (Bộ thương lượng tài nguyên)", "Ví dụ dễ hiểu: Giống như 'Ông Quản Đốc' trong một xưởng may có hàng trăm công nhân (máy chủ). Ai đang rảnh rỗi, ai đang bận bù đầu, máy nào còn bao nhiêu RAM, YARN nắm hết và phân công công việc sao cho đều, để không ai bị quá tải."),
    ("MapReduce", "Mô hình xử lý và tính toán phân tán", "Ví dụ dễ hiểu: Bạn có 10 thùng sách cần đếm số trang. Thay vì 1 mình bạn hì hục đếm hết 10 thùng (rất lâu), bạn chia 10 thùng cho 10 người bạn (bước Map - phân bổ), mỗi người tự đếm thùng của mình. Đếm xong, 10 người đó đưa các con số cho bạn để bạn cộng lại ra số tổng (bước Reduce - tổng hợp)."),
    ("In-memory", "In-memory computing (Tính toán trên bộ nhớ RAM)", "Ví dụ dễ hiểu: Giống như bạn đang làm toán mà để sách ngay trên mặt bàn (RAM), cần là lật ra xem ngay lập tức (tốc độ ánh sáng). Còn cách cũ (ghi ổ cứng) giống như sách cất dưới tận tầng hầm, mỗi lần cần tra công thức lại chạy xuống lấy, cực kỳ chậm. Đây là lý do Spark nhanh hơn MapReduce rất nhiều.")
]

session4_terms = [
    ("CLI", "Command Line Interface (Giao diện dòng lệnh)", "Ví dụ dễ hiểu: Thay vì dùng chuột bấm 'click click' vào biểu tượng thư mục trên màn hình máy tính (như chúng ta hay làm), bạn mở màn hình đen lên và gõ các dòng chữ mật mã như các hacker trong phim để ra lệnh cho máy tính."),
    ("NameNode", "Nút trung tâm / Máy chủ chính", "Ví dụ dễ hiểu: Trong một thư viện sách khổng lồ (HDFS), NameNode chính là 'Bà thủ thư' cầm cuốn sổ mục lục. Bà không tự tay giữ cuốn sách nào cả, nhưng bạn hỏi sách tên gì, bà sẽ lật sổ ra chỉ cho bạn chính xác sách đó nằm ở kệ số mấy, ngăn số mấy (DataNode)."),
    ("DataNode", "Nút dữ liệu / Máy chủ chứa dữ liệu", "Ví dụ dễ hiểu: Chính là các 'Kệ sách' thực tế trong thư viện, nơi trực tiếp chứa các cuốn sách (các khối dữ liệu đã bị chia nhỏ)."),
    ("WORM", "Write Once, Read Many (Ghi một lần, đọc nhiều lần)", "Ví dụ dễ hiểu: Giống như đĩa CD ca nhạc ngày xưa. Bạn 'chép đĩa' (Write) một lần duy nhất, sau đó đĩa bị khóa lại không cho sửa xóa nội dung bên trong nữa. Bù lại, bạn có thể bỏ đĩa vào máy nghe đi nghe lại (Read) bao nhiêu lần cũng được, khỏi lo vô tình ấn nhầm nút xóa file."),
    ("WAL", "Write-Ahead Log (Ghi nhật ký trước khi làm)", "Ví dụ dễ hiểu: Giống như nguyên tắc 'Ghi vào sổ trước khi cất tiền vào két'. Khi thu ngân nhận tiền, việc đầu tiên bắt buộc là gõ ngay vào máy tính (Log), sau đó mới thò tay bỏ tiền vào két. Lỡ cúp điện đúng lúc đang bỏ tiền, khi mở máy lên vẫn còn dòng chữ báo đã nhận tiền để đối soát lại không bị mất.")
]

session5_terms = [
    ("RM", "ResourceManager (Quản lý tài nguyên tổng)", "Ví dụ dễ hiểu: Là 'Tổng giám đốc' của toàn bộ hệ thống YARN, người ngồi trên cao nhất nắm giữ chiếc chìa khóa kho tài nguyên (CPU, RAM) của hàng trăm máy chủ bên dưới."),
    ("NM", "NodeManager (Quản lý máy trạm)", "Ví dụ dễ hiểu: Là 'Trưởng chi nhánh' quản lý duy nhất một tòa nhà (một máy chủ). Nhiệm vụ là canh chừng xem tòa nhà mình còn trống bao nhiêu phòng (RAM), rồi cứ vài giây lại gọi điện (báo cáo Heartbeat) lên cho Tổng giám đốc (RM)."),
    ("AM", "ApplicationMaster (Quản lý một ứng dụng)", "Ví dụ dễ hiểu: Là 'Trưởng dự án' được thuê riêng cho một nhiệm vụ cụ thể (Ví dụ: xây 1 cái nhà). Ông này sẽ chạy lên Tổng giám đốc (RM) để xin cấp vật tư và con người, rồi đi xuống đốc thúc các Trưởng chi nhánh (NM) mở cửa cho công nhân vào làm. Cất nhà xong thì ông này biến mất (hủy AM)."),
    ("JVM", "Java Virtual Machine (Máy ảo Java)", "Ví dụ dễ hiểu: Giống như một 'Thông dịch viên' ảo. Đoạn code bạn viết ra được ông thông dịch viên này dịch trực tiếp sang ngôn ngữ máy cho Windows, Mac hay Linux hiểu. Hadoop dùng Java nên phải nhờ thông dịch viên này làm việc liên tục."),
    ("GC", "Garbage Collection (Thu gom rác bộ nhớ)", "Ví dụ dễ hiểu: Giống như 'Cô lao công' dọn dẹp trong máy tính. Khi máy tính tính toán xong một bài toán, các tờ giấy nháp (bộ nhớ RAM tạm) vứt lung tung sẽ được Cô lao công đi gom lại vứt đi để lấy chỗ trống làm bài khác. Nếu dọn không kịp (rác xả quá nhiều), máy tính sẽ báo lỗi ngập rác (GC Overhead Limit Exceeded).")
]

sessions = [
    ("BÀI GIẢI BUỔI 1", session1_terms),
    ("BÀI GIẢI BUỔI 2", session2_terms),
    ("BÀI GIẢI BUỔI 3", session3_terms),
    ("BÀI GIẢI BUỔI 4", session4_terms),
    ("BÀI GIẢI BUỔI 5", session5_terms)
]

for session_title, terms in sessions:
    doc.add_heading(session_title, level=1)
    for acronym, full, vi_desc in terms:
        p = doc.add_paragraph()
        run1 = p.add_run(f"📌 {acronym}")
        run1.bold = True
        run1.font.color.rgb = RGBColor(0, 102, 204)
        run1.font.size = Pt(13)
        
        run2 = p.add_run(f" — {full}\n")
        run2.italic = True
        run2.font.color.rgb = RGBColor(100, 100, 100)
        
        p.add_run(f"{vi_desc}\n")

output_path = os.path.join(output_dir, "Tonghop.docx")
doc.save(output_path)
print(f"Generated {output_path}")

