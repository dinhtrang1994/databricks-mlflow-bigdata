import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def set_cell_background(cell, color_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=70, bottom=70, left=90, right=90):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def format_academic_table(table, col_widths):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    tblPr = table._tbl.tblPr
    borders_xml = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="102C57"/>\n'
        f'  <w:bottom w:val="single" w:sz="8" w:space="0" w:color="102C57"/>\n'
        f'  <w:left w:val="none"/>\n'
        f'  <w:right w:val="none"/>\n'
        f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E0E0E0"/>\n'
        f'  <w:insideV w:val="none"/>\n'
        f'</w:tblBorders>'
    )
    tblPr.append(borders_xml)

    for row_idx, row in enumerate(table.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        if row_idx == 0:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

        for col_idx, cell in enumerate(row.cells):
            if col_idx < len(col_widths):
                cell.width = Inches(col_widths[col_idx])
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            
            for p in cell.paragraphs:
                p.paragraph_format.line_spacing = 1.15
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    if row_idx == 0:
                        r.font.size = Pt(10)
                        r.font.bold = True
                        r.font.color.rgb = RGBColor(255, 255, 255)
                    else:
                        r.font.size = Pt(9.5)

def create_de_cuong_docx(output_path):
    doc = docx.Document()

    # Căn lề chuẩn A4
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(0.8)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(40, 40, 40)
    normal_style.paragraph_format.line_spacing = 1.25
    normal_style.paragraph_format.space_after = Pt(4)

    # Tiêu đề trường / khóa học
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_after = Pt(4)
    run_inst = p_inst.add_run('TRƯỜNG ĐẠI HỌC QUẢN LÝ VÀ CÔNG NGHỆ TPHCM\nKHÓA HỌC BIGDATA UFM_BD2')
    run_inst.font.name = 'Times New Roman'
    run_inst.font.size = Pt(11)
    run_inst.font.bold = True
    run_inst.font.color.rgb = RGBColor(90, 90, 90)

    # Tiêu đề báo cáo
    p_head = doc.add_paragraph()
    p_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_head.paragraph_format.space_before = Pt(8)
    p_head.paragraph_format.space_after = Pt(10)
    run_head = p_head.add_run('BÁO CÁO ĐỀ CƯƠNG ĐỒ ÁN CUỐI KHÓA BIG DATA')
    run_head.font.name = 'Times New Roman'
    run_head.font.size = Pt(16)
    run_head.font.bold = True
    run_head.font.color.rgb = RGBColor(16, 44, 87)

    # Khung tên đề tài
    p_topic = doc.add_paragraph()
    p_topic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_topic.paragraph_format.space_before = Pt(4)
    p_topic.paragraph_format.space_after = Pt(14)
    p_topic.paragraph_format.line_spacing = 1.3
    r_t1 = p_topic.add_run('ĐỀ TÀI: ')
    r_t1.bold = True
    r_t1.font.size = Pt(12.5)
    r_t1.font.color.rgb = RGBColor(192, 57, 43)

    r_t2 = p_topic.add_run('DỰ ĐOÁN RỦI RO GIAO HÀNG TRỄ (LATE DELIVERY RISK PREDICTION) TRONG CHUỖI CUNG ỨNG THIẾT BỊ ĐIỆN TỬ TOÀN CẦU CỦA SAMSUNG ELECTRONICS')
    r_t2.bold = True
    r_t2.font.size = Pt(12.5)
    r_t2.font.color.rgb = RGBColor(24, 43, 73)

    # Metadata Table
    meta_table = doc.add_table(rows=0, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    meta_items = [
        ('Giảng viên hướng dẫn:', 'Trần Mạnh Tường', RGBColor(192, 57, 43)),
        ('Người thực hiện đề tài:', 'Đinh Nguyễn Huyền Trang', RGBColor(16, 44, 87)),
        ('Mã số sinh viên (MSSV):', '2403700115', None),
        ('Trường đại học:', 'Trường Đại học Quản lý và Công nghệ TPHCM', None),
        ('Khóa học đào tạo:', 'BigData UFM_BD2', None),
        ('Nền tảng thực thi:', 'Databricks Lakehouse Platform (Databricks Community Cloud)', None),
        ('Kiến trúc luồng dữ liệu:', 'Medallion Architecture (Bronze - Silver - Gold Delta Tables)', None),
        ('Quy mô tập dữ liệu:', '500.000 bản ghi chuỗi cung ứng toàn cầu, 22 trường thuộc tính (133.5 MB)', None)
    ]

    for label, val, c_rgb in meta_items:
        row_c = meta_table.add_row().cells
        p0 = row_c[0].paragraphs[0]
        p0.paragraph_format.line_spacing = 1.15
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(f'• {label}')
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(10.5)
        r0.font.bold = True
        
        p1 = row_c[1].paragraphs[0]
        p1.paragraph_format.line_spacing = 1.15
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(val)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(10.5)
        r1.font.bold = True
        if c_rgb:
            r1.font.color.rgb = c_rgb

        set_cell_margins(row_c[0], top=30, bottom=30, left=40, right=40)
        set_cell_margins(row_c[1], top=30, bottom=30, left=40, right=40)
        row_c[0].width = Inches(2.1)
        row_c[1].width = Inches(4.2)

    doc.add_page_break()

    def add_heading_1(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(6)
        h.paragraph_format.keep_with_next = True
        r = h.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(16, 44, 87)
        return h

    # LỜI CẢM ƠN
    add_heading_1('LỜI CẢM ƠN')
    p_tk1 = doc.add_paragraph()
    p_tk1.paragraph_format.line_spacing = 1.25
    p_tk1.paragraph_format.space_after = Pt(6)
    p_tk1.add_run('Lời đầu tiên, em xin gửi lời cảm ơn chân thành và sâu sắc nhất đến Thầy ')
    r_gv = p_tk1.add_run('Trần Mạnh Tường')
    r_gv.bold = True
    r_gv.font.color.rgb = RGBColor(192, 57, 43)
    p_tk1.add_run(', giảng viên trực tiếp giảng dạy và tận tình hướng dẫn môn học Dữ Liệu Lớn (BigData) (Khóa học BigData UFM_BD2). Trong suốt quá trình học tập và hoàn thiện đề án, Thầy đã luôn dành thời gian quý báu truyền đạt những kiến thức chuyên môn sâu sắc về công nghệ Big Data, điện toán phân tán PySpark, nền tảng Databricks Lakehouse, đồng thời tận tâm gợi mở những góc nhìn ứng dụng thực tế đầy giá trị trong ngành Logistics và Chuỗi cung ứng toàn cầu.')

    p_tk2 = doc.add_paragraph()
    p_tk2.paragraph_format.line_spacing = 1.25
    p_tk2.paragraph_format.space_after = Pt(6)
    p_tk2.add_run('Em xin bày tỏ lòng biết ơn sâu sắc đến ')
    r_sic = p_tk2.add_run('Chương trình Samsung Innovation Campus (SIC)')
    r_sic.bold = True
    r_sic.font.color.rgb = RGBColor(192, 57, 43)
    p_tk2.add_run(' – đơn vị đã dày công thiết kế, xây dựng chương trình đào tạo Dữ liệu lớn thực chiến và trao tặng suất học bổng quý giá, mở ra cơ hội tiếp cận nền tảng công nghệ Big Data tiên tiến cho người học.')

    p_tk3 = doc.add_paragraph()
    p_tk3.paragraph_format.line_spacing = 1.25
    p_tk3.paragraph_format.space_after = Pt(6)
    p_tk3.add_run('Em xin trân trọng cảm ơn Ban Giám hiệu cùng Quý Thầy/Cô ')
    r_ufm = p_tk3.add_run('Trường Đại học Tài chính - Marketing (UFM)')
    r_ufm.bold = True
    r_ufm.font.color.rgb = RGBColor(16, 44, 87)
    p_tk3.add_run(' đã chu đáo tổ chức khóa đào tạo BigData UFM_BD2 với môi trường học thuật chuyên nghiệp và sự hỗ trợ tận tâm trong suốt quá trình học tập.')

    p_tk4 = doc.add_paragraph()
    p_tk4.paragraph_format.line_spacing = 1.25
    p_tk4.paragraph_format.space_after = Pt(6)
    p_tk4.add_run('Đặc biệt, em xin gửi lời tri ân chân thành đến Ban Giám hiệu và Quý Thầy/Cô ')
    r_umt = p_tk4.add_run('Trường Đại học Quản lý và Công nghệ TPHCM (UMT)')
    r_umt.bold = True
    r_umt.font.color.rgb = RGBColor(16, 44, 87)
    p_tk4.add_run(' – ngôi trường em đang theo học, đã luôn tạo điều kiện thuận lợi, hỗ trợ và là cầu nối vững chắc mang lại cho em cơ hội quý báu được tiếp cận và nhận suất học bổng ý nghĩa này để phát triển năng lực chuyên môn.')

    p_tk5 = doc.add_paragraph()
    p_tk5.paragraph_format.line_spacing = 1.25
    p_tk5.paragraph_format.space_after = Pt(6)
    p_tk5.add_run('Em cũng xin gửi lời cảm ơn đến toàn thể các anh/chị học viên lớp BigData UFM_BD2 đã luôn đồng hành, chia sẻ kiến thức và cùng nhau nỗ lực. Dù bản thân đã dành nhiều tâm huyết nghiên cứu trên tập dữ liệu lớn 500.000 dòng để hoàn thiện đề cương, song bài báo cáo chắc chắn khó tránh khỏi những thiếu sót. Em rất mong tiếp tục nhận được những nhận xét, góp ý và chỉ dẫn quý báu từ Thầy để giải pháp ngày càng hoàn thiện hơn.')

    p_tk6 = doc.add_paragraph()
    p_tk6.paragraph_format.space_after = Pt(8)
    p_tk6.add_run('Kính chúc Thầy dồi dào sức khỏe, luôn tràn đầy niềm vui, hạnh phúc và gặt hái thêm nhiều thành tựu rực rỡ trong sự nghiệp giáo dục!').italic = True

    p_sign = doc.add_paragraph()
    p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sign.paragraph_format.space_after = Pt(12)
    p_sign.paragraph_format.line_spacing = 1.2
    r_s1 = p_sign.add_run('TP. Hồ Chí Minh, ngày 22 tháng 10 năm 2026\nSinh viên thực hiện\n')
    r_s1.font.size = Pt(11)
    r_s2 = p_sign.add_run('Đinh Nguyễn Huyền Trang\n')
    r_s2.bold = True
    r_s2.font.size = Pt(11.5)
    r_s2.font.color.rgb = RGBColor(16, 44, 87)
    r_s3 = p_sign.add_run('MSSV: 2403700115')
    r_s3.font.size = Pt(10.5)

    doc.add_page_break()

    # I. Tính cấp thiết
    add_heading_1('I. TÍNH CẤP THIẾT CỦA ĐỀ TÀI & BÀI TOÁN KINH DOANH TẠI SAMSUNG ELECTRONICS')
    p = doc.add_paragraph()
    p.add_run('Trong chuỗi cung ứng toàn cầu của Samsung Electronics (tập trung sản xuất tại các tổ hợp SEVT Thái Nguyên, SEV Bắc Ninh, SEHC TP.HCM và phân phối đi Bắc Mỹ, Tây Âu, Châu Á), thiết bị điện tử công nghệ cao (Flagship Smartphones Galaxy S26 Ultra/Z Fold, High-end Laptops, Smart TVs 8K, Linh kiện bán dẫn Wafer 3nm) phải đối mặt với những thách thức vận hành sống còn:')
    
    b1 = doc.add_paragraph(style='List Bullet')
    b1.add_run('Giá trị lô hàng cực cao: ').bold = True
    b1.add_run('Mỗi kiện hàng pallet hoặc container có giá trị hàng triệu USD; vốn lưu động bị ứ đọng trên đường vận chuyển làm phát sinh chi phí cơ hội và chi phí bảo hiểm khổng lồ.')

    b2 = doc.add_paragraph(style='List Bullet')
    b2.add_run('Áp lực cam kết SLA hợp đồng B2B: ').bold = True
    b2.add_run('Hợp đồng phân phối cho các tập đoàn bán lẻ quốc tế (Best Buy, Amazon, FPT Shop, Thế Giới Di Động) quy định mức phạt vi phạm giao trễ cực nặng (5-10% giá trị hợp đồng mỗi tuần trễ).')

    b3 = doc.add_paragraph(style='List Bullet')
    b3.add_run('Nguy cơ đứt gãy lắp ráp JIT (Just-In-Time): ').bold = True
    b3.add_run('Sự chậm trễ của các linh kiện bán dẫn (wafer, vi xử lý) sẽ làm ngưng trệ dây chuyền sản xuất của các tổ hợp nhà máy quy mô lớn.')

    p_sol = doc.add_paragraph()
    p_sol.add_run('Mục tiêu giải pháp: ').bold = True
    p_sol.add_run('Ứng dụng công nghệ Big Data (PySpark) và Machine Learning (Spark MLlib) trên nền tảng Databricks Lakehouse để tự động nhận diện và cảnh báo sớm các đơn hàng có nguy cơ trễ hạn ngay từ lúc phát hành vận đơn, giúp phòng Logistics chủ động điều hướng (Dynamic Order Routing) và tái phân bổ phương thức vận tải.')

    # Ghi chú về nguồn gốc dữ liệu
    add_heading_1('II. GHI CHÚ VỀ NGUỒN GỐC VÀ TÍNH CHẤT CỦA BỘ DỮ LIỆU (DATA SOURCE NOTE)')
    p_note = doc.add_paragraph()
    p_note.add_run('Nhằm đảm bảo tính minh bạch học thuật và tuân thủ các quy định về đạo đức nghiên cứu, tác giả làm rõ bản chất của tập dữ liệu nghiên cứu như sau:')
    
    n1 = doc.add_paragraph(style='List Bullet')
    n1.add_run('Tính bảo mật doanh nghiệp (Confidentiality & Trade Secret): ').bold = True
    n1.add_run('Dữ liệu vận đơn và nhật ký giao dịch thực tế của Samsung Electronics và Samsung SDS Cello là bí mật kinh doanh tuyệt mật, chịu ràng buộc bởi các thỏa thuận bảo mật thông tin (Non-Disclosure Agreement - NDA) và không được phép công khai ra bên ngoài doanh nghiệp.')

    n2 = doc.add_paragraph(style='List Bullet')
    n2.add_run('Phương pháp luận xây dựng dữ liệu (Enterprise Simulation Methodology): ').bold = True
    n2.add_run('Để phục vụ mục đích nghiên cứu học thuật và đáp ứng yêu cầu xử lý Dữ liệu lớn (Big Data) của môn học, tập dữ liệu ')
    n2.add_run('Samsung_Electronics_Supply_Chain_500K.csv (500.000 bản ghi, 22 thuộc tính)').bold = True
    n2.add_run(' được xây dựng theo phương pháp mô phỏng doanh nghiệp chuẩn hóa (High-Fidelity Enterprise Synthetic SCM Dataset).')

    n3 = doc.add_paragraph(style='List Bullet')
    n3.add_run('Cơ sở thực tiễn và tính chân thực: ').bold = True
    n3.add_run('Tập dữ liệu mô phỏng chính xác cấu trúc chuỗi cung ứng của Samsung tại Việt Nam (SEVT Thái Nguyên, SEV Bắc Ninh, SEHC TP.HCM) và các hub công nghệ (Gumi Hàn Quốc, Austin Mỹ), danh mục sản phẩm cao cấp (Galaxy S/Fold, Wafer bán dẫn), cự ly vận chuyển quốc tế (800 - 15.000 km), thời gian thông quan hải quan quốc tế và cảm biến IoT theo dõi chấn động, nhiệt độ pin lithium.')

    n4 = doc.add_paragraph(style='List Bullet')
    n4.add_run('Chuẩn mực đối chiếu học thuật: ').bold = True
    n4.add_run('Bộ dữ liệu được chuẩn hóa tương thích với cấu trúc biến số của bộ dữ liệu nghiên cứu chuỗi cung ứng mở quốc tế DataCo Smart Supply Chain Dataset (DataCo Global / Kaggle Benchmark).')

    # III. Mô hình 5Vs
    add_heading_1('III. ĐẶC TÍNH DỮ LIỆU LỚN THEO MÔ HÌNH 5Vs (BIG DATA 5Vs FRAMEWORK)')
    doc.add_paragraph('Bài toán thỏa mãn toàn diện 5 tiêu chí của Dữ liệu lớn theo chuẩn rubric đánh giá môn học:')

    table_5v = doc.add_table(rows=1, cols=2)
    hdr_cells = table_5v.rows[0].cells
    hdr_cells[0].text = 'Đặc tính 5Vs'
    hdr_cells[1].text = 'Biểu hiện trong Chuỗi cung ứng Toàn cầu Samsung Electronics'
    set_cell_background(hdr_cells[0], '102C57')
    set_cell_background(hdr_cells[1], '102C57')

    data_5v = [
        ('1. Volume (Quy mô)', 'Tập dữ liệu quy mô 500.000 dòng giao dịch (133.5 MB), vượt quá năng lực xử lý ổn định của Excel cá nhân, đòi hỏi tính toán song song phân tán trên cụm máy chủ Databricks.'),
        ('2. Velocity (Tốc độ)', 'Dữ liệu vận đơn, nhật ký quét barcode trạm trung chuyển (Hubs) và thông điệp cảm biến IoT cập nhật liên tục từ hệ thống TMS, WMS toàn cầu.'),
        ('3. Variety (Đa dạng)', 'Dữ liệu có cấu trúc (bảng đơn hàng, cự ly km, giá bán, khối lượng) kết hợp bán cấu trúc (log cảm biến nhiệt độ/chấn động IoT, dữ liệu thời tiết, tọa độ GPS).'),
        ('4. Veracity (Độ tin cậy)', 'Xử lý các vấn đề dữ liệu thực tế: missing values, ngoại lai cảm biến, độ trễ cập nhật trạng thái thông quan hải quan bằng pipeline làm sạch phân tán PySpark.'),
        ('5. Value (Giá trị kinh tế)', 'Giúp giảm 25% - 35% tỷ lệ đơn trễ, tiết kiệm hàng triệu USD tiền phạt vi phạm SLA và duy trì uy tín thương hiệu Samsung đối với đối tác chiến lược.')
    ]

    for item, desc in data_5v:
        row_cells = table_5v.add_row().cells
        row_cells[0].text = item
        row_cells[1].text = desc
        row_cells[0].paragraphs[0].runs[0].font.bold = True

    format_academic_table(table_5v, [1.8, 4.5])

    # IV. Kiến trúc Medallion Lakehouse
    add_heading_1('IV. KIẾN TRÚC MEDALLION LAKEHOUSE & QUY TRÌNH 5 BƯỚC')
    doc.add_paragraph('Triển khai theo quy chuẩn kiến trúc Medallion Lakehouse 3 tầng trên Databricks:')

    s1 = doc.add_paragraph(style='List Bullet')
    s1.add_run('Bước 1 - Bronze Layer (Raw Ingestion): ').bold = True
    s1.add_run('Nạp tệp CSV 500.000 dòng vào DBFS (dbfs:/FileStore/tables/) và lưu trữ dưới dạng bảng Delta Lake thô (raw_electronics_shipping_bronze) có hỗ trợ giao dịch ACID.')

    s2 = doc.add_paragraph(style='List Bullet')
    s2.add_run('Bước 2 - Silver Layer (Distributed Data Cleaning): ').bold = True
    s2.add_run('Loại bỏ rò rỉ dữ liệu tương lai (drop Actual_Transit_Days và Delay_Days), xử lý giá trị khuyết thiếu và lưu vào bảng Delta cleaned_electronics_shipping_silver.')

    s3 = doc.add_paragraph(style='List Bullet')
    s3.add_run('Bước 3 - Spark SQL Analytics: ').bold = True
    s3.add_run('Tính toán KPIs kinh doanh, tỷ lệ trễ hạn theo phương thức vận tải, đối tác và phân tích xếp hạng Window Function DENSE_RANK().')

    s4 = doc.add_paragraph(style='List Bullet')
    s4.add_run('Bước 4 - Gold Layer (Spark MLlib Pipeline): ').bold = True
    s4.add_run('Xây dựng Pipeline học máy phân tán (OneHotEncoder, VectorAssembler, StandardScaler, RandomForestClassifier), đánh giá ROC-AUC đạt 0.8873, Accuracy 80.68%, F1 0.8074 và lưu bảng Gold late_delivery_predictions_gold.')

    s5 = doc.add_paragraph(style='List Bullet')
    s5.add_run('Bước 5 - Business Insights & Strategy: ').bold = True
    s5.add_run('Đề xuất 3 chiến lược hành động: Dynamic Routing, Proactive SLA Alert 48h, Regional Buffer Hubs.')

    # Lưu file
    doc.save(output_path)
    print(f'[OK] Xuất thành công đề cương đồ án tại: {output_path}')

if __name__ == '__main__':
    path_de_cuong = 'd:/Ai/BD2/DO AN/03_Bao_Cao_Tieu_Luan/DE_CUONG_DO_AN_BIGDATA_LATE_DELIVERY.docx'
    create_de_cuong_docx(path_de_cuong)
