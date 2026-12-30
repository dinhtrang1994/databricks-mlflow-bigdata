# BÁO CÁO TỰ HỌC & BÀI LÀM Ở NHÀ — BUỔI 18
**Chủ đề:** Nền tảng Machine Learning & Các thuật toán kinh điển trong kinh doanh  
**Học phần:** Big Data Modeling and AI  
**Sinh viên thực hiện:** Đinh Nguyễn Huyền Trang  
**Mã số sinh viên (MSSV):** 2403700115  
**Trường:** Đại học Quản lý và Công nghệ TPHCM (UMT)  

---

# PHẦN 1: CÂU TRẢ LỜI 5 CÂU HỎI TỰ KIỂM TRA (PHẦN 6)

### Câu 1: (R/U) Phân biệt sự khác nhau cơ bản giữa Tham số mô hình (Model Parameters) và Siêu tham số (Hyperparameters). Cho 1 ví dụ cụ thể với thuật toán Cây quyết định (Decision Tree).

**Thưa Thầy, em xin trình bày câu trả lời như sau:**

Theo em tìm hiểu qua bài giảng và tài liệu học tập, sự khác nhau cơ bản giữa hai khái niệm này nằm ở chỗ: giá trị đó do mô hình tự rút ra khi học hay do người làm phân tích phải cài đặt trước.

* **Tham số mô hình (Model Parameters):** 
  - Là những thông số nội tại mà mô hình tự động học được từ tập dữ liệu huấn luyện (Train set). Chúng ta không thể can thiệp trực tiếp để gán giá trị cố định cho chúng, mà mô hình sẽ tối ưu hóa dần qua các phép tính toán (như giải thuật Gradient Descent hay đo lường độ tinh khiết Gini).
  - *Ví dụ:* Trong phương trình hồi quy, các hệ số góc $w$ và hệ số chặn $b$ chính là tham số mô hình.

* **Siêu tham số (Hyperparameters):** 
  - Là các thông số do chính người lập trình/phân tích dữ liệu tự thiết lập trước khi nhấn lệnh cho mô hình bắt đầu học (`fit`). Mục đích của siêu tham số là điều khiển cấu trúc mô hình và hạn chế tình trạng mô hình bị học vẹt.
  - *Ví dụ:* Số vòng lặp huấn luyện, tốc độ học (learning rate), độ sâu tối đa của cây.

* **Ví dụ cụ thể với thuật toán Cây quyết định (Decision Tree):**
  - **Siêu tham số (em tự đặt trước khi chạy code):** Em thiết lập `max_depth = 5` (giới hạn cây chỉ phân nhánh tối đa 5 tầng để không bị quá khớp) và `min_samples_split = 10` (nút phải có ít nhất 10 quan sát mới tiếp tục tách nhánh).
  - **Tham số mô hình (cây tự học ra sau khi quét dữ liệu):** Sau khi chạy xong, cây tự tìm ra ngưỡng cắt tối ưu tại từng nút (ví dụ: nút gốc chọn tách theo điều kiện *"Thu nhập <= 15 triệu"* hay *"Thời gian đi làm >= 2 năm"*) và phân phối xác suất tại các nút lá cuối cùng.

---

### Câu 2: (R/U) Trình bày hiện tượng Quá khớp (Overfitting). Dấu hiệu nhận biết khi so sánh độ chính xác (Accuracy/Loss) trên tập Huấn luyện (Train set) và tập Kiểm thử (Test set) là gì?

**Thưa Thầy, em xin giải thích hiện tượng này như sau:**

* **Hiện tượng Quá khớp (Overfitting):**
  - Quá khớp xảy ra khi mô hình học quá sâu vào từng chi tiết nhỏ, học cả các dữ liệu nhiễu (noise) và những đặc điểm ngẫu nhiên của riêng tập Train. 
  - Điều này giống như một bạn sinh viên học tủ đúng những câu hỏi cũ trong đề cương: khi làm lại đề cương thì đạt điểm tối đa 10/10, nhưng khi bước vào phòng thi gặp một đề bài mới với câu hỏi biến tấu một chút thì bạn lại lúng túng và làm sai. Trong học máy, hiện tượng này làm mô hình mất đi tính tổng quát hóa (Generalization).

* **Dấu hiệu nhận biết rõ nhất khi đối chiếu Train set và Test set:**
  1. **Về độ chính xác (Accuracy / F1-Score):** Trên tập Train, mô hình cho kết quả rất đẹp (thậm chí đạt 98% – 100%), nhưng khi đem kiểm thử trên tập Test độc lập thì độ chính xác giảm sút mạnh (chỉ còn khoảng 60% – 70%). Khoảng chênh lệch giữa hai tập (Generalization Gap) càng lớn thì mô hình bị overfit càng nặng.
  2. **Về hàm mất mát (Loss):** Khi vẽ đồ thị theo dõi quá trình học, đường `Train Loss` liên tục đi xuống gần mức 0; trong khi đó đường `Test Loss` sau khi hạ xuống một mức nhất định thì bắt đầu quay đầu tăng ngược trở lại.

---

### Câu 3: (Ap) Một ứng dụng gọi xe công nghệ muốn định giá cuốc xe linh hoạt (Dynamic Pricing) theo thời gian thực dựa trên tình trạng mưa ngập, giờ cao điểm và số lượng tài xế quanh khu vực. Đây là bài toán Hồi quy (Regression) hay Phân loại (Classification)? Hãy xác định Label và 4 Features quan trọng nhất.

**Thưa Thầy, theo góc nhìn phân tích của em:**

* **Phân loại bài toán:**
  - Đây là bài toán **Hồi quy (Regression)** thuộc nhóm Học có giám sát (Supervised Learning).
  - *Lý do:* Giá cước chuyến xe (hoặc hệ số nhân giá) là một giá trị số thực liên tục ($y \in \mathbb{R}^+$), ví dụ: 35,000 đồng, 52,500 đồng hoặc hệ số nhân $1.4 \times$. Đây không phải là việc xếp dữ liệu vào các nhóm nhãn rời rạc (như Đúng/Sai hay Đạt/Không đạt) nên không thể là bài toán Phân loại.

* **Biến mục tiêu (Label - $y$):**
  - Giá tiền cước của cuốc xe (VNĐ) hoặc Hệ số nhân giá động (Surge Multiplier, ví dụ: từ 1.0 đến 3.0).

* **4 Đặc trưng (Features - $X$) quan trọng nhất:**
  1. `driver_availability`: Mật độ tài xế đang trực tuyến và ở trạng thái sẵn sàng đón khách trong bán kính 1 – 2 km (đại diện cho Cung).
  2. `demand_request_rate`: Số lượng người dùng mở app tìm xe tại khu vực đó trong vòng 5 – 10 phút gần nhất (đại diện cho Cầu).
  3. `weather_condition`: Mức độ mưa và nguy cơ ngập nước cục bộ tại thời điểm đặt xe (dữ liệu lượng mưa mm/h).
  4. `traffic_congestion_index`: Mức độ kẹt xe trên lộ trình di chuyển (thời gian ước tính di chuyển thực tế so với thời gian trong điều kiện đường thông thoáng).

---

### Câu 4: (Ap) Cho ma trận nhầm lẫn (Confusion Matrix) của mô hình phát hiện hồ sơ xin việc giả mạo: TP = 80, FN = 20, FP = 10, TN = 890. Hãy tính độ nhạy (Recall) và độ chính xác dự báo dương tính (Precision) của mô hình.

**Thưa Thầy, em xin trình bày các bước tính toán như sau:**

Quy ước: Lớp dương tính (Positive) là hồ sơ giả mạo; Lớp âm tính (Negative) là hồ sơ thật.

* **1. Tính Độ nhạy (Recall):**
  $$\text{Recall} = \frac{TP}{TP + FN} = \frac{80}{80 + 20} = \frac{80}{100} = 0.80 = 80\%$$
  - *Ý nghĩa thực tế:* Trong thực tế có 100 hồ sơ giả mạo nộp vào, mô hình của chúng ta đã phát hiện và chặn lại được 80 hồ sơ (đạt tỷ lệ 80%), tuy nhiên vẫn còn để lọt lưới 20 hồ sơ gian lận (chiếm 20%).

* **2. Tính Độ chính xác dự báo dương tính (Precision):**
  $$\text{Precision} = \frac{TP}{TP + FP} = \frac{80}{80 + 10} = \frac{80}{90} \approx 0.8889 = 88.89\%$$
  - *Ý nghĩa thực tế:* Trong tổng số 90 hồ sơ mà hệ thống gắn cờ cảnh báo là "Giả mạo", thì có 80 hồ sơ đúng là giả thật (đạt tỷ lệ chính xác gần 88.9%), còn 10 hồ sơ là người ứng tuyển trung thực nhưng bị hệ thống nghi ngờ nhầm (chiếm khoảng 11.1%).

---

### Câu 5: (An/Ev) Tại sao trong ngành Y tế và Tài chính - Ngân hàng, người ta thường chấp nhận hy sinh chỉ số Precision để tối đa hóa chỉ số Recall? Phân tích thiệt hại kinh tế/xã hội của hai loại sai lầm: False Positive và False Negative.

**Thưa Thầy, theo em nguyên nhân chính bắt nguồn từ việc chi phí gánh chịu giữa hai loại sai lầm này có sự chênh lệch quá lớn (chi phí bất đối xứng):**

Trong quản trị rủi ro, việc bỏ sót một mối nguy hiểm thực sự sẽ để lại hậu quả nghiêm trọng hơn rất nhiều so với việc cảnh báo nhầm. Do đó, người thiết kế mô hình bắt buộc phải ưu tiên đẩy chỉ số **Recall** lên cao nhất có thể.

* **Phân tích thiệt hại thực tế qua hai bài toán:**

1. **Trong Y tế (Chẩn đoán bệnh hiểm nghèo như Ung thư):**
   - **Báo động nhầm (False Positive):** Một người hoàn toàn khỏe mạnh nhưng kết quả chụp chiếu nghi ngờ có khối u. 
     + *Hậu quả:* Bệnh nhân lo lắng trong vài ngày và phải làm thêm xét nghiệm sinh thiết lần 2 để kiểm tra lại. Sau khi xét nghiệm lại sẽ giải tỏa được tâm lý.
   - **Bỏ lọt bệnh (False Negative):** Một bệnh nhân thực tế đã mắc ung thư giai đoạn sớm, nhưng máy lại kết luận là bình thường.
     + *Hậu quả:* Bệnh nhân bỏ lỡ giai đoạn vàng để chữa trị, tế bào ung thư lây lan dẫn đến nguy cơ tử vong. Tổn thất về tính mạng con người là không gì bù đắp được.
   - $\to$ *Quyết định:* Bác sĩ thà chấp nhận chẩn đoán nghi ngờ nhầm 10 người khỏe để yêu cầu xét nghiệm thêm, còn hơn là để lọt 1 ca bệnh nặng khiến bệnh nhân mất đi cơ hội cứu sống.

2. **Trong Ngân hàng (Phát hiện Rửa tiền & Gian lận giao dịch):**
   - **Báo động nhầm (False Positive):** Một giao dịch chuyển tiền hợp pháp bị hệ thống tạm giữ lại yêu cầu xác minh.
     + *Hậu quả:* Khách hàng có thể cảm thấy hơi phiền phức và phải nhập mã OTP bổ sung hoặc trả lời điện thoại của ngân hàng.
   - **Bỏ lọt gian lận (False Negative):** Một giao dịch rửa tiền phi pháp hoặc tin tặc rút tiền của khách hàng bị mô hình bỏ qua.
     + *Hậu quả:* Ngân hàng bị thất thoát dòng tiền, mất uy tín thương hiệu và đặc biệt là bị Ngân hàng Nhà nước xử phạt hành chính rất nặng, thậm chí có nguy cơ bị rút giấy phép hoạt động.
   - $\to$ *Quyết định:* Doanh nghiệp chấp nhận để nhân viên tổng đài vất vả gọi xác minh nhầm một số giao dịch bình thường nhằm đổi lấy sự an toàn tuyệt đối cho toàn bộ hệ thống dòng tiền.

---

# PHẦN 2: BÁO CÁO KẾT QUẢ THỰC HÀNH VỚI AI (PROMPT 2 & PROMPT 3)

### 1. Báo cáo Prompt 2: Thiết kế giải pháp mô hình tự động duyệt hồ sơ vay tín chấp tiêu dùng dưới 50 triệu đồng trong 5 phút

Đóng vai trò là chuyên viên phân tích dữ liệu cho dự án ngân hàng số, em xin đề xuất cấu trúc giải pháp như sau:

#### (1) Đề xuất 8 biến đầu vào (Features) để đánh giá người vay:
1. `income_verified`: Thu nhập ròng hàng tháng được đối soát qua sao kê lương hoặc tài khoản ngân hàng.
2. `cic_credit_history`: Điểm tín dụng và lịch sử trả nợ trên hệ thống CIC (kiểm tra xem có từng dính nợ xấu nhóm 2 trở lên trong 3 năm qua hay không).
3. `dti_ratio`: Tỷ lệ tổng nghĩa vụ nợ phải trả hàng tháng trên tổng thu nhập (Debt-to-Income).
4. `telecom_stability`: Thời gian sử dụng số điện thoại chính chủ (trên 1–2 năm) và lịch sử đóng tiền cước viễn thông/điện thoại đúng hạn.
5. `utility_payment_record`: Lịch sử thanh toán đều đặn các hóa đơn sinh hoạt như tiền điện, nước, internet.
6. `work_tenure_months`: Số tháng làm việc liên tục tại cơ quan/doanh nghiệp hiện tại.
7. `bank_account_balance_avg`: Số dư bình quân duy trì trong tài khoản thanh toán trong 3 tháng gần nhất.
8. `social_security_status`: Tình trạng tham gia bảo hiểm xã hội liên tục (tra cứu qua cơ sở dữ liệu VssID).

#### (2) Lựa chọn thuật toán:
- **Lựa chọn của em:** Em ưu tiên lựa chọn **Mô hình Hồi quy Logistic (Logistic Regression) kết hợp xây dựng Bảng điểm tín dụng (Credit Scorecard)** thay vì dùng các mô hình quá phức tạp như Random Forest hay Mạng nơ-ron (Deep Learning).
- **Lý do lựa chọn:**
  - *Tính minh bạch và giải trình pháp lý:* Theo quy định của ngành ngân hàng, khi từ chối cấp tín dụng cho khách hàng, ngân hàng phải giải thích được lý do thỏa đáng (ví dụ: do tỷ lệ nợ trên thu nhập quá cao, hoặc do điểm CIC thấp). Logistic Regression có các trọng số $\beta$ rất rõ ràng, giúp xuất ra các mã lý do từ chối cụ thể. Trong khi đó, Random Forest là mô hình "hộp đen", rất khó giải trình mạch lạc trước các đợt thanh tra của cơ quan quản lý.
  - *Thời gian phản hồi nhanh:* Thuật toán tính toán rất nhẹ, hoàn toàn trả kết quả chỉ trong vài chục mili-giây, đảm bảo cam kết duyệt khoản vay trong vòng 5 phút của ngân hàng số.

#### (3) Quy trình kiểm thử (Validation strategy):
- Sử dụng phương pháp kiểm định theo mốc thời gian (**Out-of-Time Validation - OOT**): Huấn luyện mô hình trên dữ liệu quá khứ (ví dụ năm 2023 đến đầu 2024), sau đó mang đi kiểm thử trên các tháng gần nhất của năm 2024 để đảm bảo mô hình vẫn thích nghi tốt khi điều kiện kinh tế thay đổi.
- Kết hợp chia tập kiểm định phân tầng (Stratified K-Fold CV) để giữ nguyên tỷ lệ nợ xấu vốn rất thấp trong tập dữ liệu.

---

### 2. Báo cáo Prompt 3: Phản biện mô hình dự đoán khách hàng rời mạng (Churn Prediction) đạt độ chính xác 98.5%

Khi nhận được báo cáo về mô hình Random Forest dự đoán khách hàng rời mạng đạt Accuracy lên tới 98.5% và được đề xuất đưa lên hệ thống thật ngay, em nhận thấy đây là con số đáng ngờ và cần đặt ra 3 câu hỏi chất vấn:

1. **"Tỷ lệ khách hàng rời mạng thực tế trong tập dữ liệu là bao nhiêu phần trăm?"**
   - *Điểm nghi vấn:* Trong mảng viễn thông, tỷ lệ khách hàng rời mạng hàng tháng thường chỉ rơi vào khoảng 1% đến 2%. Nếu một mô hình đơn giản chỉ cần đoán bừa tất cả mọi người là "Không rời mạng" thì độ chính xác hiển nhiên cũng đã đạt 98% – 99%. Độ chính xác cao ở đây rất có thể là một con số ảo do dữ liệu bị mất cân bằng trầm trọng (Imbalanced Data), trong khi khả năng phát hiện đúng khách rời mạng thực sự (Recall) có thể bằng 0.

2. **"Mô hình có đang bị rò rỉ dữ liệu từ tương lai (Data Leakage) hay không?"**
   - *Điểm nghi vấn:* Em cần người phát triển mô hình liệt kê chi tiết các biến đầu vào. Rất có thể tác giả đã vô tình đưa vào những thông tin chỉ phát sinh sau khi khách hàng đã có ý định rời mạng, ví dụ như: `ngay_yeu_cau_cat_mang`, `so_lan_goi_hoi_thu_tuc_huy_sim`, hoặc `trang_thai_khoa_tai_khoan`. Nếu dùng dữ liệu tương lai để dự đoán chuyện hiện tại thì kết quả trên máy tính rất cao nhưng khi đưa ra môi trường thật mô hình sẽ mất tác dụng.

3. **"Chỉ số Precision và Recall trên tập Test độc lập là bao nhiêu?"**
   - *Điểm nghi vấn:* Cần xem ma trận nhầm lẫn để biết rõ: Nếu mô hình báo một khách hàng sắp rời mạng thì xác suất đúng là bao nhiêu? Nếu Precision quá thấp, phòng Marketing sẽ tốn rất nhiều tiền gửi voucher ưu đãi cho những người vốn dĩ không hề có ý định bỏ dịch vụ. Ngược lại nếu Recall thấp, nhà mạng sẽ tiếp tục để mất khách hàng VIP mà không hề hay biết.

---

# PHẦN 3: BÀI HỌC RÚT RA VÀ CÂU HỎI THẮC MẮC TRÊN LỚP

### 1. Bài học tâm đắc nhất của em sau buổi tự học:
- Em nhận ra rằng trong các bài toán kinh doanh, **không phải cứ mô hình phức tạp và có Accuracy cao ngất ngưởng là mô hình tốt nhất**. Khả năng giải thích được quyết định của mô hình (Explainability) và việc thấu hiểu bối cảnh dữ liệu (như hiện tượng mất cân bằng nhãn hay chi phí sai sót) mới là yếu tố quyết định sự thành công khi áp dụng AI vào thực tế doanh nghiệp.

### 2. Câu hỏi em muốn xin ý kiến Thầy trên lớp:
> *"Thưa Thầy, đối với các bài toán có tỷ lệ dữ liệu mất cân bằng quá cao (như phát hiện gian lận thẻ tín dụng chỉ có khoảng 0.01% giao dịch vi phạm), thì việc em dùng các kỹ thuật sinh dữ liệu nhân tạo như SMOTE hay điều chỉnh trọng số lớp (`class_weight`) trong mô hình sẽ đem lại hiệu quả thực tế và đáng tin cậy hơn ạ?"*
