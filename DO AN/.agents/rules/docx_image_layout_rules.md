# QUY TẮC BẢO ĐẢM TRÌNH BÀY HÌNH ẢNH & BẢNG BIỂU TRONG FILE WORD (.DOCX) CHUẨN HỌC THUẬT

Để loại bỏ triệt để 100% lỗi chồng hình, chồng chữ, đè chữ lên ảnh, rớt chú thích sang trang khác, hoặc vỡ cột bảng khi người dùng chỉnh sửa hay xuất tài liệu Word (.docx), hệ thống và lập trình viên BẮT BUỘC tuân thủ các quy tắc sau:

---

## 1. Quy tắc Line Spacing: Paragraph chứa hình PHẢI đặt `line_spacing = 1.0` (Single)
* **Nguyên nhân gây lỗi chồng chữ:** Nếu đoạn văn chứa hình có `line_spacing = Pt(...)` (chiều cao dòng cố định), Microsoft Word sẽ ép chiều cao dòng bằng đúng số Pt đó (ví dụ 14pt). Bức ảnh cao 200pt sẽ bị các đoạn văn tiếp theo kéo lên và đè chồng lên toàn bộ bức ảnh.
* **Quy chuẩn bắt buộc:**
  ```python
  p_img = doc.add_paragraph()
  p_img.paragraph_format.line_spacing = 1.0  # BẮT BUỘC: Giãn dòng 1.0 (Single), không dùng Pt cố định
  ```

---

## 2. Quy tắc Phân Tách Đoạn Văn: Hình ảnh và Chú thích PHẢI ở 2 Paragraph riêng biệt
* **Quy chuẩn bắt buộc:**
  - **Paragraph 1 (Chứa hình):** Chỉ chứa duy nhất thẻ ảnh, căn giữa (`WD_ALIGN_PARAGRAPH.CENTER`), khoảng cách trên `space_before = Pt(12)`, khoảng cách dưới `space_after = Pt(3)`.
  - **Paragraph 2 (Chứa chú thích - Caption):** Chỉ chứa text chú thích (*Hình X.Y: ...*), căn giữa, chữ nghiêng (Italic), kích thước 10pt, màu sắc nhã nhặn (`RGBColor(80, 80, 80)`), `space_before = Pt(3)`, `space_after = Pt(12)`.

---

## 3. Quy tắc Khóa Khối Nguyên Khối (`keep_with_next` & `keepLines`): Không để hình tách rời chú thích
* Paragraph chứa hình ảnh BẮT BUỘC phải bật thuộc tính:
  ```python
  p_img.paragraph_format.keep_with_next = True
  pPr_img = p_img._p.get_or_add_pPr()
  pPr_img.append(parse_xml(f'<w:keepLines {nsdecls("w")}/>'))
  pPr_img.append(parse_xml(f'<w:keepNext {nsdecls("w")}/>'))
  ```
* Thuộc tính này đảm bảo Word coi hình ảnh và chú thích là một khối nguyên khối (Atomic Unit): khi người dùng gõ thêm bất kỳ đoạn văn bản nào bên trên, Word sẽ chuyển cả hình lẫn chú thích sang trang mới cùng nhau, không bao giờ để hình ở cuối trang trước còn chú thích rớt sang trang sau.

---

## 4. Quy tắc Giới Hạn Kích Thước: Khống chế chiều rộng trong vùng in an toàn
* Khổ giấy A4 chuẩn rộng 8.27 inches. Trừ lề trái (1.0") và lề phải (0.8"), vùng in tối đa là 6.47 inches.
* Chiều rộng hình ảnh chèn vào tối đa chỉ từ **`5.2` đến `5.6` inches** (`width=Inches(5.2)` đến `width=Inches(5.6)`).
* Không bao giờ để hình ảnh vượt quá 5.8 inches để tránh việc Word tự động nén hoặc đẩy trang gây vỡ bố cục.

---

## 5. Quy tắc Nội Dòng (In-Line with Text): Tuyệt đối không dùng Floating Shapes
* Hình ảnh chèn qua `run.add_picture()` tự động là InlineShape.
* Tuyệt đối không chuyển sang Wrap Text dạng "Square", "Behind Text" hoặc "In Front of Text", vì các chế độ Floating sẽ làm hình trôi tự do khi tài liệu được chỉnh sửa thêm bớt chữ trên các máy tính khác nhau.

---

## 6. Quy tắc Chống Đè Chữ Trong Biểu Đồ (Matplotlib Auto-Wrap Label Rule)
* Đối với mọi biểu đồ tạo bằng Matplotlib/Seaborn:
  - Nếu tên nhãn danh mục (category label) trên trục X dài hơn 12 ký tự, **BẮT BUỘC phải ngắt dòng `\n` thành 2 dòng**.
  - Ví dụ: `'Air Standard\n(Consolidated)'`, `'Cross-Border\nHigh-Speed Trucking'`, `'Ocean Container\n(FCL)'`.
  - Luôn thiết lập `figsize=(9.2, 5.0)`, độ rộng cột `width=0.45 - 0.50` và lưu ảnh với `dpi=300`, `bbox_inches='tight'` để đảm bảo khoảng cách giữa các nhãn luôn thoáng đãng.

---

## 7. Quy tắc Khóa Bảng Biểu (Fixed Layout Table & Alignment)
* Mọi bảng biểu trong Word phải được khóa cấu trúc:
  ```python
  tblPr = table._tbl.tblPr
  tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
  tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="9072" w:type="dxa"/>')) # 6.3 inches
  ```
* Bật `<w:cantSplit/>` trên từng dòng để không bị ngắt đôi dòng chữ qua trang.
* Bật `<w:tblHeader/>` trên dòng tiêu đề để tự động lặp lại khi sang trang mới.
* Phân bổ độ rộng: Cột văn bản dài được cấp độ rộng lớn (2.0 - 4.6 inches), cột số liệu/tỷ lệ được căn giữa (`CENTER`) và tối ưu độ rộng vừa khít (0.8 - 1.3 inches).
