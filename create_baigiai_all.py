import os
import shutil
import docx
from docx.shared import Pt

# Setup folders
output_dir = r"d:\Ai\BD2\baigiai"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Move session 1
old_session1 = r"d:\Ai\BD2\baitapvenha\baigiai_session_01.docx"
if os.path.exists(old_session1):
    shutil.move(old_session1, os.path.join(output_dir, "baigiai_session_01.docx"))

# Data for generation
data = {
    "baigiai_session_02.docx": [
        ("BÀI GIẢI BÀI TẬP BUỔI 02", 0),
        ("Câu 1: On-premise và Public Cloud", 1),
        ("- On-premise: Ưu điểm là bảo mật tối đa, kiểm soát hoàn toàn hệ thống. Nhược điểm là chi phí đầu tư ban đầu (CAPEX) cực cao, khó mở rộng (scale) nhanh chóng.\n- Public Cloud: Ưu điểm là mở rộng linh hoạt (elasticity), dùng bao nhiêu trả bấy nhiêu (pay-as-you-go). Nhược điểm là phụ thuộc nhà cung cấp (vendor lock-in) và rủi ro rò rỉ dữ liệu.", -1),
        ("Câu 2: Edge Computing", 1),
        ("Edge Computing (Tính toán biên) là xử lý dữ liệu tại nơi nó sinh ra (gần thiết bị IoT) thay vì đẩy hết lên Cloud trung tâm. Cần thiết vì giúp giảm độ trễ (latency), tiết kiệm băng thông mạng và cho phép thiết bị hoạt động bình thường khi mất kết nối internet.", -1),
        ("Câu 3: ACID Transactions", 1),
        ("- Atomicity (Nguyên tử): Mọi thao tác trong giao dịch đều thành công hoặc đều thất bại hoàn toàn.\n- Consistency (Nhất quán): Dữ liệu luôn giữ được trạng thái hợp lệ trước và sau giao dịch.\n- Isolation (Cô lập): Các giao dịch chạy song song không làm ảnh hưởng lẫn nhau.\n- Durability (Bền vững): Giao dịch đã thành công thì dữ liệu sẽ được lưu lại vĩnh viễn dù hệ thống có sập.", -1),
        ("Câu 4: Kiến trúc Data Lakehouse", 1),
        ("Data Lakehouse là sự kết hợp điểm mạnh của Data Lake (lưu trữ khổng lồ mọi định dạng với chi phí rẻ) và Data Warehouse (quản trị schema, hỗ trợ giao dịch ACID, tối ưu truy vấn). Nó giải quyết nhược điểm: chi phí cao/cứng nhắc của DW và đầm lầy dữ liệu/thiếu ACID của DL.", -1),
        ("Câu 5: Lưu tệp Parquet", 1),
        ("df.to_parquet('gdp.parquet')", -1),
        ("Câu 6: Đo thời gian đọc Parquet", 1),
        ("df_parquet = pd.read_parquet('gdp.parquet')", -1),
        ("Câu 7: So sánh dung lượng", 1),
        ("size_parquet = os.path.getsize('gdp.parquet') / 1024", -1),
        ("Câu 8: Truy vấn chọn cột", 1),
        ("df_subset = pd.read_parquet('gdp.parquet', columns=['Country Name', 'Value'])", -1),
        ("Câu 9: Columnar Storage", 1),
        ("Lưu trữ dạng dòng (CSV) đọc dữ liệu lần lượt từng dòng từ trái sang phải, tốn IO khi chỉ muốn lấy 1 cột. Lưu trữ dạng cột (Parquet) lưu các giá trị của cùng 1 cột kề nhau trên ổ cứng. Do đó truy vấn chỉ quét đúng cột cần thiết, giúp tăng tốc độ đọc I/O và cho phép nén dữ liệu rất hiệu quả.", -1),
        ("Câu 10: Tình huống WinMart", 1),
        ("- Phương án A (Cloud): Tốn băng thông khổng lồ (truyền 30.000 luồng video), độ trễ cao, rủi ro bảo mật nhưng quản lý tập trung mô hình.\n- Phương án B (Edge-to-AI): Tiết kiệm băng thông, độ trễ nhận diện cực thấp, bảo vệ quyền riêng tư khách hàng (không truyền ảnh mặt). Tuy nhiên, chi phí trang bị thiết bị Edge mạnh tại cửa hàng cao hơn.", -1),
        ("Câu 11: Sự cần thiết của ACID trong Lakehouse", 1),
        ("Nếu thiếu ACID, khi một luồng đang ghi/cập nhật dữ liệu vào thư mục mà luồng khác lại đang đọc, người đọc sẽ nhận dữ liệu rác, thiếu nhất quán (dirty read) hoặc lỗi hỏng file (file corruption).", -1),
        ("Câu 12: Tình huống tập đoàn Viễn thông (Hybrid Cloud)", 1),
        ("Mô hình Hybrid Cloud cho phép dữ liệu nhạy cảm (thông tin cá nhân KH) được xử lý và lưu trữ hoàn toàn On-premise để tuân thủ pháp luật. Các dữ liệu sau khi được ẩn danh (anonymized) sẽ được đẩy lên Public Cloud để sử dụng tài nguyên mạnh mẽ chạy ML/AI.", -1),
        ("Câu 13: Time Travel", 1),
        ("Time Travel hoạt động dựa trên Transaction Log ghi lại mọi phiên bản thay đổi (commit). Lợi ích: Cho phép kiểm toán (audit), khôi phục dữ liệu lỡ xóa nhầm, và tái tạo lại chính xác báo cáo của tuần trước để đối soát (reproducibility).", -1),
        ("Câu 14: Lợi ích Public Cloud cho MVP", 1),
        ("Sử dụng Serverless/Managed Database giúp doanh nghiệp không tốn tiền mua máy chủ (CAPEX = 0), triển khai cực nhanh chỉ trong vài ngày. Nếu thử nghiệm thất bại, họ chỉ cần tắt dịch vụ là ngừng tốn tiền, rủi ro cực thấp.", -1),
        ("Câu 15: Metadata Layer", 1),
        ("Lớp Metadata quản lý cấu trúc file, transaction logs và statistics. Nó thực hiện Schema Enforcement bằng cách chặn các file ghi không đúng cấu trúc. Nó tối ưu truy vấn bằng cách dùng min/max statistics để bỏ qua (skip) các block dữ liệu không chứa thông tin cần tìm.", -1),
        ("Câu 16: Rủi ro Vendor Lock-in", 1),
        ("Doanh nghiệp sẽ khó đổi sang nền tảng khác và bị ép giá gia hạn. Giải pháp: Lưu dữ liệu thô bằng Open Formats (Parquet, Iceberg, Delta) trên Object Storage. Như vậy dữ liệu vẫn thuộc sở hữu của mình và có thể dùng công cụ mã nguồn mở khác đọc được.", -1),
        ("Câu 17: Hệ thống xe tự hành", 1),
        ("Edge (Biên): Xử lý nhận diện vật cản, phanh khẩn cấp bắt buộc xử lý tại Edge vì độ trễ (latency) phải tính bằng mili-giây để cứu mạng người. Cloud (Trung tâm): Huấn luyện lại mô hình AI, tổng hợp thống kê không đòi hỏi thời gian thực.", -1),
        ("Câu 18: Schema Enforcement", 1),
        ("Schema Enforcement hoạt động như người gác cổng. Khi có luồng dữ liệu chuẩn bị ghi vào, nó so sánh cấu trúc (tên cột, kiểu dữ liệu). Nếu sai lệch, nó từ chối ghi (fail the write job) ngay lập tức, ngăn dữ liệu rác lọt vào.", -1),
        ("Câu 19: Tình huống Ngân hàng", 1),
        ("Không cần thiết. Đối soát thẻ tín dụng là nghiệp vụ có cấu trúc rõ ràng, quy định khắt khe. Một Data Warehouse truyền thống (như Teradata, Oracle) là hoàn toàn tối ưu cho báo cáo này. Data Lakehouse bị dư thừa khi không có dữ liệu phi cấu trúc.", -1),
        ("Câu 20: Lập luận phản biện", 1),
        ("Phản đối. SaaS tiện lợi nhưng nếu không am hiểu kiến trúc, luồng dữ liệu sẽ được thiết kế sai, dẫn đến 'hóa đơn Cloud bùng nổ' do vòng lặp quét dữ liệu thừa, bảo mật lỏng lẻo và hiệu năng kém khi quy mô tăng cao.")
    ],
    "baigiai_session_03.docx": [
        ("BÀI GIẢI BÀI TẬP BUỔI 03", 0),
        ("Câu 1: Batch vs Stream", 1),
        ("Batch gom dữ liệu lớn lại xử lý định kỳ (latency cao: tính bằng giờ, ngày). Stream xử lý dữ liệu liên tục ngay khi nó sinh ra (latency thấp: mili-giây, giây).", -1),
        ("Câu 2: Phát hiện gian lận thẻ", 1),
        ("Nên dùng Stream Processing. Việc khóa thẻ cần được thực hiện ngay lập tức trong vài mili-giây để ngăn chặn kẻ gian thanh toán.", -1),
        ("Câu 3: Hadoop Components", 1),
        ("HDFS: Lưu trữ dữ liệu phân tán trên nhiều máy. YARN: Quản lý tài nguyên CPU/RAM của toàn cụm. MapReduce: Khung tính toán phân tán (chia nhỏ tác vụ tính toán).", -1),
        ("Câu 4: In-memory computing của Spark", 1),
        ("Spark chạy nhanh hơn nhờ In-memory computing: Lưu trữ dữ liệu trung gian vào RAM thay vì ghi xuống đĩa cứng (HDFS) như MapReduce, tiết kiệm cực nhiều chi phí đọc/ghi I/O trên ổ cứng.", -1),
        ("Câu 5-14: Câu lệnh Docker & CLI", 1),
        ("5: mkdir -p data/raw output/processed\n6: docker compose up -d\n7: docker ps\n8: localhost:8080 (Số Alive Workers: 1)\n9: docker exec -it spark-master /bin/bash\n10: docker logs spark-master\n11: curl -o data/raw/sample.csv https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv\n12: docker cp sample.csv spark-master:/opt/bitnami/spark/data/\n13: docker compose down -v\n14: spark://spark-master:7077", -1),
        ("Câu 15: Lỗi Worker kết nối Master", 1),
        ("Nguyên nhân: 1) Container Master chưa khởi động xong hoàn toàn. 2) Sai cấu hình SPARK_MASTER_URL, mạng Docker (network) chưa thông hoặc port 7077 bị chặn.", -1),
        ("Câu 16: OOM khi cấu hình RAM", 1),
        ("Hệ điều hành sẽ cảnh báo thiếu RAM vật lý, container Docker có thể bị lỗi OOM-Killed (Out Of Memory) hoặc toàn bộ máy bị treo do hệ điều hành sử dụng Swap disk làm RAM ảo.", -1),
        ("Câu 17: Báo cáo doanh thu 500 triệu dòng", 1),
        ("Thuộc loại Batch Processing. Dùng Spark kinh tế và nhanh hơn RDBMS vì Spark phân tán đọc ghi song song trên nhiều node và xử lý trên RAM, trong khi RDBMS bị nghẽn index và disk I/O.", -1),
        ("Câu 18: On-premises vs Public Cloud cho Startup", 1),
        ("Startup nên chọn Public Cloud. Nó giúp triển khai ngay lập tức, vốn đầu tư ban đầu thấp, và có thể mở rộng (scale) linh hoạt theo sự tăng trưởng của lượng người dùng.", -1),
        ("Câu 19: Vai trò Apache Kafka", 1),
        ("Kafka đóng vai trò bộ đệm (buffer). Nếu đẩy trực tiếp vào HDFS lúc Black Friday, HDFS sẽ quá tải I/O và sập. Kafka giữ lượng traffic khổng lồ đó trên RAM/Disk để HDFS từ từ hút về xử lý.", -1),
        ("Câu 20: Pipeline Camera Giao thông", 1),
        ("Stream Processing (Spark Streaming): Phát hiện xe vượt đèn đỏ (cần real-time để phạt nguội). Batch Processing: Tổng hợp lưu lượng xe theo khung giờ/ngày gửi báo cáo thống kê vào cuối tuần.")
    ],
    "baigiai_session_04.docx": [
        ("BÀI GIẢI BÀI TẬP BUỔI 04", 0),
        ("Câu 1: Metadata trên RAM", 1),
        ("Việc lưu trên RAM giúp truy xuất thông tin cực kỳ nhanh. Rủi ro: Dung lượng RAM hạn chế số lượng file tối đa, và nếu mất điện đột ngột có thể mất metadata chưa kịp ghi ra disk.", -1),
        ("Câu 2: WORM (Write Once, Read Many)", 1),
        ("Đơn giản hóa quản lý vì dữ liệu phân tán không cần cơ chế khóa đồng bộ (distributed locks) phức tạp khi nhiều người cùng sửa.", -1),
        ("Câu 3: Secondary NameNode", 1),
        ("Nhiệm vụ: Gộp fsimage và edits log lại để giảm dung lượng file log. Không thay thế NameNode ngay được vì trạng thái gộp thường có độ trễ so với real-time.", -1),
        ("Câu 4: DataNode hỏng", 1),
        ("NameNode phát hiện qua Heartbeat (3s/lần) bị mất. NameNode sẽ lệnh cho các DataNode đang giữ bản sao (replica) còn lại chép đẻ (replicate) sang DataNode khác để đủ số lượng bản sao quy định.", -1),
        ("Câu 5-14: Câu lệnh HDFS", 1),
        ("5: docker ps | grep namenode\n6: hdfs dfs -ls /\n7: hdfs dfs -mkdir -p /user/bigdata/data\n8: hdfs dfs -put sample.csv /user/bigdata/data/\n9: hdfs dfs -cat /user/bigdata/data/sample.csv\n10: hdfs dfs -stat \"%r\" /user/bigdata/data/sample.csv\n11: hdfs dfs -setrep -w 1 /user/bigdata/data/sample.csv\n12: hdfs dfs -get /user/bigdata/data/sample.csv /tmp/downloaded_sample.csv\n13: hdfs dfsadmin -report\n14: hdfs dfs -rm /user/bigdata/data/sample.csv", -1),
        ("Câu 15: Phân chia Block", 1),
        ("Chia thành 4 block (1MB, 1MB, 1MB, 0.5MB). Với rep=2, tổng dung lượng trên ổ cứng = 3.5MB x 2 = 7.0MB.", -1),
        ("Câu 16: Phân tích fsck", 1),
        ("Lệnh trả về thông tin từng block (ID: blk_xxx) và danh sách các IP/hostname của DataNode (datanode1, datanode2) đang giữ bản sao của block đó.", -1),
        ("Câu 17: Datanode chết (Under-replicated)", 1),
        ("Trạng thái file sẽ là Under-replicated (chỉ còn 1 replica). Tuy nhiên client vẫn đọc được nội dung bình thường từ datanode2 còn sống.", -1),
        ("Câu 18: Phục hồi sự cố", 1),
        ("NameNode sẽ copy block từ datanode2 sang một node khác (nếu có). Khi datanode1 bật lại, số bản sao lên thành 3 (Over-replicated). NN sẽ xóa bớt bản sao thừa.", -1),
        ("Câu 19: Tham số skipTrash", 1),
        ("skipTrash xóa vĩnh viễn không vào thùng rác. Trong môi trường doanh nghiệp, tuyệt đối không dùng trong kịch bản tự động để phòng ngừa xóa nhầm không có cơ hội khôi phục.", -1),
        ("Câu 20: WAL và khôi phục", 1),
        ("Mọi thay đổi đều được ghi vào edits log. Khi khởi động, NN load fsimage cũ rồi chạy lại tuần tự edits log lên RAM. SNN giúp gộp fsimage sẵn, làm giảm kích thước edits log, rút ngắn thời gian khởi động NN.")
    ],
    "baigiai_session_05.docx": [
        ("BÀI GIẢI BÀI TẬP BUỔI 05", 0),
        ("Câu 1: Lập trình hàm", 1),
        ("Lập trình hàm (Functional Programming) sử dụng hàm làm đơn vị xử lý chính. map() biến đổi từng phần tử. filter() lọc phần tử thỏa mãn điều kiện. Giúp mã nguồn dễ phân tán song song.", -1),
        ("Câu 2: RM và NM", 1),
        ("ResourceManager (RM) quản lý tài nguyên toàn cụm. NodeManager (NM) nằm trên từng máy trạm. NM định kỳ báo cáo tài nguyên rảnh (Heartbeat) và tình trạng Container cho RM.", -1),
        ("Câu 3: YARN Container", 1),
        ("Container của YARN chỉ là đơn vị tài nguyên phân bổ logic (vd: 1 Core, 2GB RAM) dành riêng cho 1 tác vụ (Task). Không phải là môi trường ảo hóa HĐH như Docker.", -1),
        ("Câu 4: ApplicationMaster", 1),
        ("AM chịu trách nhiệm đàm phán tài nguyên với RM và phân bổ tác vụ cho các NodeManager để chạy Job. Mỗi Job có 1 AM riêng để nếu AM chết, chỉ job đó fail, cụm không bị ảnh hưởng.", -1),
        ("Câu 5-14: Thực hành YARN", 1),
        ("5: hdfs dfs -mkdir -p /user/bigdata/input\n6: hdfs dfs -put shakespeare.txt /user/bigdata/input/\n7: yarn jar share/hadoop/mapreduce/hadoop-mapreduce-examples-*.jar wordcount /user/bigdata/input /user/bigdata/output_wordcount\n8: yarn application -list\n9: yarn application -status application_1234_0001\n10: hdfs dfs -ls /user/bigdata/output_wordcount (tên file là part-r-00000)\n11: hdfs dfs -cat /user/bigdata/output_wordcount/part-r-00000 | head -n 20\n12: yarn application -kill application_1234_0001\n13: yarn.nodemanager.resource.memory-mb\n14: results.append((cleaned_word, 1))", -1),
        ("Câu 15: Phụ thuộc MapReduce", 1),
        ("Reduce phải gom (Shuffle) output của tất cả các Map tasks. Do đó, phải đợi Map chạy 100% hoàn tất thì quá trình Reduce logic (cộng dồn) mới bắt đầu được một cách chính xác.", -1),
        ("Câu 16: Queue out of resources", 1),
        ("Hàng đợi đã dùng hết RAM/CPU định mức. Job mới gửi lên sẽ bị chuyển vào trạng thái ACCEPTED (chờ) cho đến khi các job đang chạy kết thúc và trả lại tài nguyên.", -1),
        ("Câu 17: Fault Tolerance của AM", 1),
        ("AM không nhận được trạng thái của Task Map trên node bị chết. AM sẽ xin RM cấp container mới trên node khác và chạy lại đúng Task Map bị chết đó, job không cần chạy lại từ đầu.", -1),
        ("Câu 18: Speculative Execution", 1),
        ("Nếu 1 task Map chạy quá chậm do máy lỗi, YARN gọi máy khác chạy lại task tương tự. Đổi lại tốn gấp đôi RAM/CPU cho task đó, nhưng bảo đảm toàn bộ Job không bị kéo lùi thời gian.", -1),
        ("Câu 19: Spark vs YARN MapReduce", 1),
        ("MapReduce khởi tạo JVM Container mới cho mỗi task rồi huỷ (overhead lớn). Spark khởi tạo Executor 1 lần dạng Daemon và tái sử dụng, giữ lại dữ liệu trên RAM, giảm overhead.", -1),
        ("Câu 20: MapReduce MoMo", 1),
        ("Map: Nhận input giao dịch, xuất tuple <UserID, 1>. Shuffle/Sort: Nhóm tất cả value=1 theo cùng UserID. Reduce: Tính tổng các value của mỗi UserID. Xuất top 10.")
    ]
}

for filename, content_list in data.items():
    doc = docx.Document()
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(11)
    
    for item in content_list:
        text, level = item[0], item[1]
        if level == 0:
            doc.add_heading(text, level=0)
        elif level == 1:
            doc.add_heading(text, level=1)
        elif level == -1:
            if "\n5:" in text or "df.to_parquet" in text or "df_parquet =" in text or "size_parquet =" in text or "df_subset =" in text or "results.append" in text:
                p = doc.add_paragraph(text)
                for run in p.runs:
                    run.font.name = 'Courier New'
            else:
                doc.add_paragraph(text)
                
    output_path = os.path.join(output_dir, filename)
    doc.save(output_path)
    print(f"Generated {output_path}")

