import sys
sys.stdout.reconfigure(encoding='utf-8')

import pandas as pd
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

# Danh sách dữ liệu các SKILL hỗ trợ Đồ án Logistics & Machine Learning
data = [
    {
        "STT": 1,
        "Nhóm Giai Đoạn": "1. Khai Thác & Làm Sạch Dữ Liệu",
        "Tên Skill": "web-crawler",
        "Mục Đích & Chức Năng Chính": "Tự động thu thập (cào) dữ liệu từ website công cộng, sàn TMĐT (Shopee, Tiki) bằng API nội bộ hoặc HTML scraper.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Thu thập giá bán, lượt mua, điểm đánh giá của hàng ngàn sản phẩm TMĐT để làm dữ liệu phân tích sản phẩm bán chạy.",
        "Từ Khóa Kích Hoạt": "cào dữ liệu shopee, lấy thông tin tiki, crawler dữ liệu bảng"
    },
    {
        "STT": 2,
        "Nhóm Giai Đoạn": "1. Khai Thác & Làm Sạch Dữ Liệu",
        "Tên Skill": "excel-data-cleaner",
        "Mục Đích & Chức Năng Chính": "Làm sạch và chuẩn hóa dữ liệu bảng tính Excel/CSV, xử lý ô trống (NaN), xóa trùng lặp và loại bỏ ngoại lai (Outliers).",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Chuẩn bị tập dữ liệu sạch sẽ trước khi đưa vào thuật toán Machine Learning hoặc SmartPLS.",
        "Từ Khóa Kích Hoạt": "làm sạch file excel, xử lý NaN, chuẩn hóa bảng tính, xóa outlier"
    },
    {
        "STT": 3,
        "Nhóm Giai Đoạn": "1. Khai Thác & Làm Sạch Dữ Liệu",
        "Tên Skill": "ma-hoa-du-lieu-khao-sat-spss",
        "Mục Đích & Chức Năng Chính": "Chuyển đổi dữ liệu khảo sát thô dạng chữ (Google Forms) sang dạng số mã hóa (1-5) và xuất file .csv kèm bảng Codebook.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Chuẩn hóa dữ liệu khảo sát người tiêu dùng / tài xế / doanh nghiệp logistics để nạp vào SmartPLS và ML.",
        "Từ Khóa Kích Hoạt": "mã hóa dữ liệu khảo sát, recode dữ liệu spss, mã hóa smartpls"
    },
    {
        "STT": 4,
        "Nhóm Giai Đoạn": "2. Nghiên Cứu Học Thuật & SmartPLS",
        "Tên Skill": "danh-gia-pls-sem",
        "Mục Đích & Chức Năng Chính": "Đánh giá mô hình đo lường (Outer Model: Loadings, Alpha, CR, AVE, HTMT) và mô hình cấu trúc (Inner Model: Beta, P-value, R2, f2).",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Kiểm định các giả thuyết nghiên cứu lý thuyết theo đúng chuẩn chương trình đào tạo của trường đại học.",
        "Từ Khóa Kích Hoạt": "đánh giá pls-sem, phân tích smartpls, outer loadings, cronbach alpha, htmt"
    },
    {
        "STT": 5,
        "Nhóm Giai Đoạn": "2. Nghiên Cứu Học Thuật & SmartPLS",
        "Tên Skill": "dong-bo-mo-hinh-thang-do-nckh",
        "Mục Đích & Chức Năng Chính": "Đồng bộ và kiểm tra chéo tính nhất quán giữa Chương 2 (Cơ sở lý thuyết), Bảng thang đo nghiên cứu và Phụ lục tham khảo.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Tránh lỗi sai lệch tên biến, mã hóa câu hỏi giữa các chương trong cuốn đồ án.",
        "Từ Khóa Kích Hoạt": "kiểm tra chéo mô hình, đối chiếu bảng thang đo, đồng bộ giả thuyết"
    },
    {
        "STT": 6,
        "Nhóm Giai Đoạn": "3. Machine Learning Chuyên Sâu",
        "Tên Skill": "machine-learning-modeler",
        "Mục Đích & Chức Năng Chính": "Xây dựng, huấn luyện và đánh giá mô hình học máy (Logistic Regression, Random Forest, Scikit-Learn) đo lường Accuracy, F1-Score.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Quy trình chuẩn để tiền xử lý, chia tập Train/Test và huấn luyện mô hình phân loại nhị phân / hồi quy.",
        "Từ Khóa Kích Hoạt": "huấn luyện mô hình học máy, phân lớp scikit-learn, đánh giá f1-score"
    },
    {
        "STT": 7,
        "Nhóm Giai Đoạn": "3. Machine Learning Chuyên Sâu",
        "Tên Skill": "du-bao-logistics-machine-learning",
        "Mục Đích & Chức Năng Chính": "Kỹ năng chuyên sâu ML cho Logistics: Dự báo trễ hẹn (Late Delivery), bom hàng (RTO), thời gian tàu cập cảng (ETA) trên tập dữ liệu Kaggle.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Giải quyết trực tiếp các bài toán logistics quy mô lớn (DataCo 180k dòng, Olist 100k dòng, AIS Maritime).",
        "Từ Khóa Kích Hoạt": "dự báo trễ hạn giao hàng, dự đoán bom hàng, xử lý dataset dataco, ml logistics"
    },
    {
        "STT": 8,
        "Nhóm Giai Đoạn": "3. Machine Learning Chuyên Sâu",
        "Tên Skill": "ket-hop-smartpls-machine-learning",
        "Mục Đích & Chức Năng Chính": "Mô hình lai 2 giai đoạn (Two-Stage Hybrid SEM-ML): Trích xuất Latent Variable Scores từ SmartPLS nạp vào ML dự báo hành vi.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Chiến lược đạt điểm 10: Vừa đúng chuẩn học thuật của khoa (SmartPLS), vừa có giải pháp ứng dụng công nghệ AI dự báo thực tế.",
        "Từ Khóa Kích Hoạt": "kết hợp smartpls và machine learning, tích hợp pls-sem với ml, xuất latent scores"
    },
    {
        "STT": 9,
        "Nhóm Giai Đoạn": "4. Định Lượng & Tối Ưu Hóa Logistics",
        "Tên Skill": "du-bao-nhu-cau-va-hoach-dinh",
        "Mục Đích & Chức Năng Chính": "Giải các bài toán dự báo nhu cầu sản xuất tiêu thụ (Moving Average, Weighted MA, Exponential Smoothing, Hồi quy tuyến tính).",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Phân tích chuỗi thời gian dự báo nhu cầu tiêu thụ hàng hóa và lập kế hoạch cung ứng.",
        "Từ Khóa Kích Hoạt": "dự báo nhu cầu logistics, tính exponential smoothing, lập kế hoạch chuỗi cung ứng"
    },
    {
        "STT": 10,
        "Nhóm Giai Đoạn": "4. Định Lượng & Tối Ưu Hóa Logistics",
        "Tên Skill": "giai-bai-tap-logistics-va-chuoi-cung-ung",
        "Mục Đích & Chức Năng Chính": "Giải quyết các bài toán định lượng quản trị tồn kho (EOQ, POQ, ROP, Safety Stock) và bài toán tối ưu hóa chi phí vận chuyển.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Đưa ra các công thức tối ưu hóa chi phí tồn kho và vận tải vào phần giải pháp Chương 5 của đồ án.",
        "Từ Khóa Kích Hoạt": "tính lượng đặt hàng tối ưu eoq, tính rop, tính tồn kho an toàn safety stock"
    },
    {
        "STT": 11,
        "Nhóm Giai Đoạn": "5. Soạn Thảo Báo Cáo Đồ Án (Word)",
        "Tên Skill": "viet-chuong1-nckh-docx",
        "Mục Đích & Chức Năng Chính": "Soạn thảo Chương 1 (Giới thiệu nghiên cứu, tính cấp thiết, mục tiêu, đối tượng, phạm vi và ý nghĩa đề tài) chuẩn Word.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Khởi tạo phần mở đầu hoàn chỉnh, định hình rõ ràng bài toán logistics cần giải quyết.",
        "Từ Khóa Kích Hoạt": "viết chương 1 nckh, soạn giới thiệu nghiên cứu, mở đầu đồ án"
    },
    {
        "STT": 12,
        "Nhóm Giai Đoạn": "5. Soạn Thảo Báo Cáo Đồ Án (Word)",
        "Tên Skill": "viet-chuong2-nckh-docx",
        "Mục Đích & Chức Năng Chính": "Soạn thảo Chương 2 (Cơ sở lý thuyết, tổng quan nghiên cứu trước, lập luận giả thuyết và xây dựng mô hình nghiên cứu đề xuất).",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Xây dựng nền tảng học thuật vững chắc cho đề tài chuỗi cung ứng.",
        "Từ Khóa Kích Hoạt": "viết chương 2 nckh, soạn cơ sở lý thuyết, định nghĩa biến số, lập luận giả thuyết"
    },
    {
        "STT": 13,
        "Nhóm Giai Đoạn": "5. Soạn Thảo Báo Cáo Đồ Án (Word)",
        "Tên Skill": "viet-chuong3-phuong-phap-nc-docx",
        "Mục Đích & Chức Năng Chính": "Soạn thảo Chương 3 (Quy trình nghiên cứu, thiết kế thang đo, phương pháp chọn mẫu khảo sát, quy trình phân tích SmartPLS & ML).",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Trình bày mạch lạc phương pháp luận nghiên cứu và quy trình xử lý dữ liệu.",
        "Từ Khóa Kích Hoạt": "viết chương 3 nckh, thiết kế quy trình nghiên cứu, soạn phương pháp định lượng"
    },
    {
        "STT": 14,
        "Nhóm Giai Đoạn": "5. Soạn Thảo Báo Cáo Đồ Án (Word)",
        "Tên Skill": "viet-chuong4-ketqua-nckh",
        "Mục Đích & Chức Năng Chính": "Soạn thảo Chương 4 (Phân tích kết quả chạy SmartPLS/ML, tự động lập bảng kết quả chuẩn APA và viết bài thảo luận kết quả).",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Trình bày toàn bộ số liệu phân tích, ma trận nhầm lẫn, độ chính xác mô hình một cách chuyên nghiệp.",
        "Từ Khóa Kích Hoạt": "viết chương 4 nckh, lập bảng kết quả spss/smartpls, thảo luận kết quả nghiên cứu"
    },
    {
        "STT": 15,
        "Nhóm Giai Đoạn": "5. Soạn Thảo Báo Cáo Đồ Án (Word)",
        "Tên Skill": "viet-chuong5-ketluan-nckh",
        "Mục Đích & Chức Năng Chính": "Soạn thảo Chương 5 (Tóm tắt kết quả chính, hàm ý quản trị, giải pháp kinh doanh logistics cho doanh nghiệp và hạn chế đề tài).",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Biến các con số toán học thành giải pháp vận hành logistics thực tế có giá trị cao.",
        "Từ Khóa Kích Hoạt": "viết chương 5 nckh, viết kết luận báo cáo, gợi ý hàm ý quản trị logistics"
    },
    {
        "STT": 16,
        "Nhóm Giai Đoạn": "5. Soạn Thảo Báo Cáo Đồ Án (Word)",
        "Tên Skill": "chuan-hoa-trich-dan-tai-lieu-tham-khao",
        "Mục Đích & Chức Năng Chính": "Chuẩn hóa trích dẫn trong bài (APA 7th/Harvard) và tự động sắp xếp danh mục tài liệu tham khảo theo quy định Bộ GD&ĐT.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Đảm bảo bài khóa luận không bị trừ điểm hình thức và danh mục tài liệu tham khảo chuẩn chỉnh.",
        "Từ Khóa Kích Hoạt": "chuẩn hóa tài liệu tham khảo, xếp danh mục tài liệu, sửa trích dẫn apa"
    },
    {
        "STT": 17,
        "Nhóm Giai Đoạn": "6. Bảo Vệ Tốt Nghiệp & Slide",
        "Tên Skill": "presentation-from-script & pptx",
        "Mục Đích & Chức Năng Chính": "Tạo slide PowerPoint (.pptx) chuyên nghiệp, hiện đại từ kịch bản thuyết trình hoặc nội dung tóm tắt của đồ án.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Tự động tạo bộ slide thuyết trình bảo vệ trước hội đồng thầy cô gồm biểu đồ và số liệu cô đọng.",
        "Từ Khóa Kích Hoạt": "tạo slide từ kịch bản, làm powerpoint thuyết trình, tạo slide bảo vệ đồ án"
    },
    {
        "STT": 18,
        "Nhóm Giai Đoạn": "6. Bảo Vệ Tốt Nghiệp & Slide",
        "Tên Skill": "on-tap-bao-ve-mon-hoc",
        "Mục Đích & Chức Năng Chính": "Soạn thảo bộ câu hỏi phản biện dự kiến của giảng viên hội đồng và gợi ý câu trả lời tương ứng để chuẩn bị bảo vệ.",
        "Ứng Dụng Trong Đồ Án Logistics & ML": "Luyện tập trả lời các câu hỏi hóc búa về SmartPLS, p-value, độ chính xác mô hình ML trước khi ra hội đồng.",
        "Từ Khóa Kích Hoạt": "soạn câu hỏi phản biện, chuẩn bị câu hỏi bảo vệ đồ án, dự báo câu hỏi giáo viên"
    }
]

df = pd.DataFrame(data)

# Xuất ra file Excel bằng openpyxl
file_name = "Danh_Sach_Skills_Logistics_ML_Do_An.xlsx"
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Skills Logistics & ML"

# Đặt tiêu đề lớn
ws.merge_cells("A1:F1")
title_cell = ws["A1"]
title_cell.value = "HỆ THỐNG SKILL HỖ TRỢ XÂY DỰNG MACHINE LEARNING & ĐỒ ÁN TỐT NGHIỆP LOGISTICS"
title_cell.font = Font(name="Arial", size=14, bold=True, color="FFFFFF")
title_cell.fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
title_cell.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[1].height = 40

# Ghi Headers
headers = list(df.columns)
ws.append(headers)
header_row = ws[2]
ws.row_dimensions[2].height = 28

for col_num, cell in enumerate(header_row, 1):
    cell.font = Font(name="Arial", size=11, bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

# Định dạng viền mỏng
thin_border = Border(
    left=Side(style='thin', color='D9D9D9'),
    right=Side(style='thin', color='D9D9D9'),
    top=Side(style='thin', color='D9D9D9'),
    bottom=Side(style='thin', color='D9D9D9')
)

# Ghi dữ liệu
fill_even = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")
fill_white = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")

for row_idx, row_data in df.iterrows():
    row_num = row_idx + 3
    ws.append(list(row_data))
    ws.row_dimensions[row_num].height = 50
    current_fill = fill_even if row_idx % 2 == 1 else fill_white
    
    for col_idx in range(1, len(headers) + 1):
        c = ws.cell(row=row_num, column=col_idx)
        c.font = Font(name="Arial", size=10)
        c.border = thin_border
        c.fill = current_fill
        
        # Căn chỉnh vị trí
        if col_idx in [1, 2]: # STT, Nhóm
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        elif col_idx == 3: # Tên Skill
            c.font = Font(name="Arial", size=10, bold=True, color="1F4E79")
            c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        else:
            c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

# Tùy chỉnh độ rộng cột
column_widths = {
    'A': 8,   # STT
    'B': 25,  # Nhóm Giai Đoạn
    'C': 32,  # Tên Skill
    'D': 45,  # Mục Đích & Chức Năng
    'E': 45,  # Ứng Dụng Trong Đồ Án
    'F': 35   # Từ Khóa Kích Hoạt
}

for col_letter, width in column_widths.items():
    ws.column_dimensions[col_letter].width = width

wb.save(file_name)
print(f"Đã xuất thành công file Excel đẹp mắt tại: {file_name}")
