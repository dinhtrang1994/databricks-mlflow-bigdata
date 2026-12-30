# QUY TẮC PHÁT TRIỂN & BẢO VỆ TÍNH TOÀN VẸN CỦA ĐỒ ÁN BIG DATA

Tài liệu này là **Quy tắc Bắt buộc (Mandatory Workspace Rules)** dành cho toàn bộ trợ lý AI và lập trình viên khi làm việc, chỉnh sửa hoặc sinh lại bất kỳ tài liệu, mã nguồn và báo cáo nào trong thư mục dự án.

---

## 1. QUY TẮC BẢO VỆ HÌNH ẢNH TRONG FILE WORD (.DOCX) - TRIỆT TIÊU 100% LỖI ĐÈ/CHỒNG HÌNH

Khi chèn hoặc cập nhật hình ảnh vào file Word (`.docx`), bắt buộc phải tuân thủ nghiêm ngặt cấu trúc khối hình ảnh nguyên khối (Atomic Figure Block):

1. **Cô lập Paragraph chứa ảnh (Dedicated Paragraph):**
   * Đoạn văn chứa ảnh chỉ được chứa duy nhất thẻ ảnh `run.add_picture()`, tuyệt đối không chèn thêm ký tự văn bản.
   * `paragraph_format.line_spacing = 1.0` (Single Line). **Tuyệt đối không dùng `line_spacing = Pt(...)`** vì chiều cao dòng cố định sẽ làm các đoạn văn sau trồi lên đè nát ảnh.
   * `paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER`.
   * `paragraph_format.space_before = Pt(12)`, `space_after = Pt(3)`.

2. **Khóa hình liền với chú thích (Keep With Next & Keep Lines):**
   * Đoạn văn chứa ảnh BẮT BUỘC phải bật `keep_with_next = True` và nhúng `<w:keepLines/>`, `<w:keepNext/>` qua XML.
   * Đảm bảo Microsoft Word luôn giữ ảnh và chú thích cùng 1 trang, không bao giờ bị rớt chú thích sang trang sau khi người dùng gõ thêm văn bản bên trên.

3. **Đoạn chú thích riêng biệt (Independent Caption Paragraph):**
   * Chú thích hình (*Hình X.Y: ...*) phải ở đoạn văn ngay sau ảnh: `alignment = CENTER`, chữ nghiêng `Italic = True`, cỡ chữ `10pt`, màu `RGBColor(80, 80, 80)`.
   * Khoảng cách: `space_before = Pt(3)`, `space_after = Pt(12)`.

4. **Giới hạn kích thước vùng in an toàn (Safe Print Margins):**
   * Khổ A4 rộng 8.27", lề trái 1.0", lề phải 0.8" $\rightarrow$ Vùng in tối đa là 6.47".
   * Kích thước ảnh chuẩn: Chiều rộng cố định từ **`5.2` đến `5.6` inches** (`width=Inches(5.2)` đến `width=Inches(5.6)`).
   * Luôn ở chế độ **In Line with Text** (nội dòng), không dùng chế độ Floating (Square/Behind Text/In Front of Text) vì sẽ bị trôi lơ lửng khi người dùng sửa file trên máy tính khác.

---

## 2. QUY TẮC VẼ BIỂU ĐỒ TRỰC QUAN (MATPLOTLIB / SEABORN) - CHỐNG ĐÈ CHỮ (TEXT OVERLAP)

Khi sinh bất kỳ biểu đồ cột hoặc biểu đồ phân tích nào (như Hình 3.1):
1. **Tự động ngắt dòng nhãn trục X (Label Auto-Wrapping):**
   * Nếu tên phân loại/nhãn dài hơn 12 ký tự, BẮT BUỘC phải ngắt dòng bằng `\n` hoặc `textwrap.fill()` thành 2 dòng (ví dụ: `Air Standard\n(Consolidated)`, `Cross-Border\nHigh-Speed Trucking`).
   * Tuyệt đối không để nguyên chuỗi ký tự dài trên 1 dòng đơn vì sẽ bị va chạm vào nhãn bên cạnh gây lỗi chồng chữ.
2. **Kích thước & Độ phân giải:**
   * Tỷ lệ khung hình chuẩn: `figsize=(9.2, 5.0)` hoặc `(10, 5.2)`.
   * Độ phân giải cao: `dpi=300`, lưu với `bbox_inches='tight'`.
   * Độ rộng cột bar chart: `width=0.45` đến `0.50` để tạo hành lang trống tối thiểu 50% giữa các cột.

---

## 3. QUY TẮC BẢO VỆ BẢNG BIỂU HỌC THUẬT (APA 7TH TABLE INTEGRITY) & ĐỘ RỘNG CỘT VỪA KHÍT NỘI DUNG (CONTENT-FITTED)

Mọi bảng biểu trong báo cáo phải tuân thủ cấu trúc bảng cố định, không biến dạng và vừa vặn thẩm mỹ:
1. **Khóa độ rộng vừa khít nội dung thực tế (Content-Fitted Column Widths):**
   * BẮT BUỘC nhúng `<w:tblLayout w:type="fixed"/>` và tính tổng độ rộng bảng `<w:tblW>` động theo công thức: `total_dxa = sum(round(w * 1440) for w in col_widths)`.
   * **Tuyệt đối không ép bảng kéo giãn tối đa ra 2 mép lề (`w:w="9072"`) khi nội dung các cột ngắn.** Việc ép giãn 9072 dxa sẽ làm các cột số liệu, mã ID bị dàn trải thô kệch, tạo khoảng trống thừa mất cân đối.
   * Bảng luôn được căn giữa trang (`table.alignment = WD_TABLE_ALIGNMENT.CENTER`).
   * Khóa độ rộng cứng ở cả 3 cấp: Cấp bảng (`<w:tblW>`), cấp cột (`table.columns[i].width = Inches(...)`), và từng ô (`cell.width = Inches(...)` kết hợp `<w:tcW w:w="{dxa}" w:type="dxa"/>`).
2. **Quy chuẩn Bảng thông tin đề tài ở Trang Bìa Chính (Cover Metadata Table):**
   * Thiết lập 2 cột nằm sát gần nhau, căn giữa trang để bố cục trang bìa cân xứng, sang trọng:
     * Cột 1 (Nhãn thông tin): Chiều rộng cố định **`1.85 inches`** (`2664 dxa`).
     * Cột 2 (Giá trị thông tin): Chiều rộng cố định **`3.35 inches`** (`4824 dxa`).
     * Tổng độ rộng bảng: **`5.20 inches`** (`7488 dxa`), căn giữa (`WD_TABLE_ALIGNMENT.CENTER`).
3. **Chống ngắt đôi dòng chữ qua trang (`cantSplit`):**
   * Bật `<w:cantSplit/>` trên 100% các dòng dữ liệu (`row._tr`).
4. **Lặp lại tiêu đề khi qua trang (`tblHeader`):**
   * Bật `<w:tblHeader/>` trên dòng tiêu đề (`rows[0]`).
5. **Căn lề chuẩn mực theo cột:**
   * Cột văn bản diễn giải: Căn lề trái (`LEFT`).
   * Cột số liệu, phần trăm, số lượng, thứ hạng: Căn lề giữa (`CENTER`).
   * Tiêu đề các cột số liệu cũng căn lề giữa.

---

## 4. QUY TẮC GOM CỤM ĐOẠN VĂN & BẢNG BIỂU CÙNG Ý TƯỞNG TRỌN VẸN TRONG 1 TRANG (ATOMIC IDEA CLUSTERING)

Để báo cáo đạt chuẩn thẩm mỹ xuất bản và không bao giờ bị tình trạng bảng biểu hoặc đoạn giải thích bị dàn trải, ngắt quãng qua nhiều trang:
1. **Nguyên tắc Khối Ý tưởng Nguyên khối (Atomic Idea Block):**
   * Mỗi cụm nội dung cùng một ý tưởng (ví dụ: Tiêu đề H2/H3 $\rightarrow$ Đoạn văn dẫn nhập $\rightarrow$ Bảng biểu/Hình ảnh minh họa $\rightarrow$ Đoạn phân tích chuyên sâu) phải được trình bày trọn vẹn trong **1 trang duy nhất**.
2. **Kỹ thuật Khóa liên kết liên tục (Keep-With-Next Chaining):**
   * Tiêu đề mục: Bắt buộc bật `keep_with_next = True` và nhúng `<w:keepNext/>`.
   * Đoạn văn dẫn dắt: Bật `keep_with_next = True` và `<w:keepLines/>` để khóa liền với bảng/hình ngay phía dưới.
   * Bảng biểu: Toàn bộ các dòng từ dòng `0` đến dòng `N-2` trong bảng BẮT BUỘC bật `keep_with_next = True` trên các đoạn văn của từng ô để bảng không bao giờ bị bẻ đôi sang trang 2.
   * Dòng cuối cùng của bảng và tiêu đề đoạn phân tích (in đậm) phía dưới: Bật `keep_with_next = True` để đoạn phân tích luôn bám sát theo bảng trên cùng một trang.
   * Đoạn nội dung phân tích (chữ thường): Bật `keep_together = True` và `<w:keepLines/>` để không bị ngắt đôi.
3. **Ngắt trang chủ động giữa các khối ý tưởng lớn:**
   * Luôn chèn `doc.add_page_break()` trước khi chuyển sang một chủ đề/tiểu mục lớn mới hoặc khi bước sang chương mới, đảm bảo mỗi trang A4 là một khối tri thức hoàn chỉnh.

---

## 5. QUY TẮC BẢO TOÀN DANH XƯNG & NỘI DUNG HỌC THUẬT

1. **Đơn vị tài trợ học bổng:** Luôn ghi đúng tên chuẩn: **Chương trình Samsung Innovation Campus (SIC)**.
2. **Tên học phần:** Luôn ghi chính xác: **Dữ Liệu Lớn (BigData)**. Tuyệt đối không thêm chữ "Trí tuệ nhân tạo" hoặc "AI" vào tên môn học hay tên đề tài.
3. **Đường dẫn Dashboard Trực Tuyến:** Giữ cố định link public live HTTPS:
   `https://deal-college-themes-newly.trycloudflare.com`
4. **Ràng buộc chỉnh sửa file Notebook (`.ipynb`):**
   * Tuyệt đối không can thiệp trực tiếp vào file JSON `.ipynb`.
   * Mọi cập nhật notebook phải thực hiện qua script `02_Code_Databricks/create_notebook_databricks.py`, sau đó chạy script này để biên dịch lại file `.ipynb`.

---

## 6. DANH SÁCH FILE NGUỒN CHÍNH (SINGLE SOURCE OF TRUTH)

* Script xuất file Word chuẩn: [03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py](file:///d:/Ai/BD2/DO%20AN/03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py)
* File Word chính thức: [03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx](file:///d:/Ai/BD2/DO%20AN/03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx)
* File Báo cáo Markdown: [03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md](file:///d:/Ai/BD2/DO%20AN/03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md)
* File Tài liệu Quarto: [04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd](file:///d:/Ai/BD2/DO%20AN/04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd)
* Script tạo Notebook: [02_Code_Databricks/create_notebook_databricks.py](file:///d:/Ai/BD2/DO%20AN/02_Code_Databricks/create_notebook_databricks.py)
