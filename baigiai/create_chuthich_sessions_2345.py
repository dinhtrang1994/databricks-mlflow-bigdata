import docx
from docx.shared import Pt, RGBColor
import os

output_dir = r"d:\Ai\BD2\baigiai\chuthich_viettat"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

def create_doc(filename, session_num, terms):
    doc = docx.Document()
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(12)

    doc.add_heading(f'GIẢI THÍCH CHI TIẾT CÁC THUẬT NGỮ VIẾT TẮT - BÀI GIẢI BUỔI {session_num}', level=0)
    doc.add_paragraph("Tài liệu này giải thích các thuật ngữ công nghệ một cách cặn kẽ, kèm theo ví dụ thực tế giúp bạn dễ hình dung nhất.\n")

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
        
    output_path = os.path.join(output_dir, filename)
    doc.save(output_path)
    print(f"Generated {output_path}")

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

create_doc("GiaiThich_ThuatNgu_Buoi2.docx", 2, session2_terms)
create_doc("GiaiThich_ThuatNgu_Buoi3.docx", 3, session3_terms)
create_doc("GiaiThich_ThuatNgu_Buoi4.docx", 4, session4_terms)
create_doc("GiaiThich_ThuatNgu_Buoi5.docx", 5, session5_terms)

