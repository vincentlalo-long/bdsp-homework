import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

script_dir = os.path.dirname(os.path.abspath(__file__))
images_dir = os.path.join(script_dir, 'images')

doc = docx.Document()

# Margins 0.8"
for s in doc.sections:
    s.top_margin = Inches(0.8)
    s.bottom_margin = Inches(0.8)
    s.left_margin = Inches(0.8)
    s.right_margin = Inches(0.8)

# Normal style
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(11)
style.font.color.rgb = RGBColor(0, 0, 0)
style.paragraph_format.line_spacing = 1.15
style.paragraph_format.space_after = Pt(3)

def add_header(title):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(14)
    run.font.name = 'Times New Roman'
    p.paragraph_format.space_after = Pt(4)

def add_subtopic(sub):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(sub)
    run.italic = True
    run.font.size = Pt(11)
    p.paragraph_format.space_after = Pt(8)

def add_meta(label, val):
    p = doc.add_paragraph()
    r1 = p.add_run(label + ': ')
    r1.bold = True
    p.add_run(val)
    p.paragraph_format.space_after = Pt(2)

def add_h1(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(12.5)
    run.font.color.rgb = RGBColor(0, 0, 0)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)

def add_h2(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11.5)
    run.font.color.rgb = RGBColor(0, 0, 0)
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(2)

def add_h3(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0, 0, 0)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)

def add_p(text, italic=False, bold=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.italic = italic
    run.bold = bold
    p.paragraph_format.space_after = Pt(3)
    return p

def add_bullet(text):
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(text)
    p.paragraph_format.space_after = Pt(2)
    return p

def add_code(text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.2)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(text)
    run.font.name = 'Consolas'
    run.font.size = Pt(9.0)
    run.font.color.rgb = RGBColor(30, 30, 30)

fig_counter = 0

def add_img(img_name, caption):
    global fig_counter
    img_path = os.path.join(images_dir, img_name)
    fig_counter += 1
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(2)
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(5.6))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_cap = p_cap.add_run(f'Hình {fig_counter}: {caption}')
        run_cap.italic = True
        run_cap.font.size = Pt(9.5)
        run_cap.font.color.rgb = RGBColor(60, 60, 60)
        p_cap.paragraph_format.space_after = Pt(6)
    else:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(f'[Chưa có ảnh: {img_name}] - Hình {fig_counter}: {caption}')
        r.italic = True
        r.font.color.rgb = RGBColor(160, 0, 0)

# ----------------- DOCUMENT HEADER -----------------
add_header('BÁO CÁO ASSIGNMENT 3')
add_subtopic('A Small Data Pipeline with HDFS, Kafka, Spark, NoSQL and Presto')
add_meta('Mã HP', 'IT4931 - BigData Storage and Processing')
add_meta('Họ và tên', 'Nguyễn Đăng Long')
add_meta('MSSV', '202400057')

# Divider
p_div = doc.add_paragraph()
p_div.paragraph_format.space_after = Pt(6)
r_div = p_div.add_run('_________________________________________________________________________________')
r_div.font.color.rgb = RGBColor(150, 150, 150)

# ----------------- SECTION 1 -----------------
add_h1('1. Environment and Data (Môi trường và Dữ liệu)')

add_h2('1.1 Thông số môi trường máy chủ (Host Hardware & OS)')
add_p('Thực nghiệm được thực hiện trên môi trường máy chủ cá nhân với cấu hình thực tế:')
add_bullet('CPU: AMD Ryzen 7 7735HS with Radeon Graphics (8 Cores, 16 Threads, Base 3.2 GHz, Turbo 4.75 GHz)')
add_bullet('RAM: 15.2 GB (~16 GB DDR5)')
add_bullet('Hệ điều hành: Microsoft Windows 11 Home Single Language / Ubuntu (WSL2)')
add_bullet('Lưu trữ: Ổ cứng SSD NVMe với dung lượng trống > 100 GB')

add_h2('1.2 Phiên bản các thành phần chính (Software Versions)')
add_p('Các phiên bản phần mềm được sử dụng:')
add_bullet('Docker Desktop: v29.8.0 (WSL2 Engine)')
add_bullet('Apache Hadoop / HDFS: v3.2.1 (Image: bde2020/hadoop-namenode & bde2020/hadoop-datanode)')
add_bullet('Apache Kafka: v4.3.1 (KRaft Mode, không sử dụng Zookeeper)')
add_bullet('Apache Spark: PySpark v4.3.0 / v3.5.x (Chế độ Local mode, Java 17 OpenJDK)')
add_bullet('MongoDB: v7.0.x (NoSQL Document Store)')
add_bullet('PrestoDB: v0.285+ (Distributed SQL Query Engine)')
add_bullet('Python: v3.11.9 / Python 3.12 (WSL2)')

add_h2('1.3 Sơ đồ kiến trúc Pipeline (Architecture Diagram)')
add_code(
'''  +-------------------------+        +--------------------------+
  | MovieLens Raw CSV       |  --->  | HDFS: Distributed Raw    |
  | ratings.csv, movies.csv |        | /user/bdsp/hw3/raw/      |
  +-------------------------+        +------------+-------------+
                                                  |
                +---------------------------------+
                v
  +-------------------------+        +--------------------------+
  | Kafka KRaft Broker      |        | PySpark (Local Mode)     |
  | Topic: ratings-5k, 30k  |        | - Schema verify, join    |
  +-------------------------+        | - GroupBy & Aggregations |
                                     +------------+-------------+
                                                  |
       +------------------------------------------+
       v
  +--------------------------+       +--------------------------+       +--------------------------+
  | HDFS: Curated Parquet    | --->  | MongoDB (NoSQL)          | <---  | PrestoDB                 |
  | & JSON Lines Summary     |       | DB: bdsp_hw3             |       | - SQL Engine over NoSQL  |
  +--------------------------+       | Coll: movie_stats        |       | - MongoDB Connector      |
                                     +--------------------------+       +--------------------------+'''
)

add_h2('1.4 Kiểm tra tập dữ liệu ban đầu (Dataset Initial Check)')
add_p('Tập dữ liệu sử dụng là bộ MovieLens Latest Small (ml-latest-small.zip) từ GroupLens:')
add_bullet('ratings.csv: Đạt đúng 100,836 bản ghi dữ liệu (đã trừ 1 dòng tiêu đề/header). Cột gồm: userId, movieId, rating, timestamp.')
add_bullet('movies.csv: Đạt đúng 9,742 bộ phim. Cột gồm: movieId, title, genres.')

# ----------------- SECTION 2 -----------------
add_h1('2. Implementation (Quá trình triển khai chi tiết)')

add_h2('2.1 HDFS: Khởi tạo cụm và lưu trữ dữ liệu thô (Part 1)')
add_p('Cụm HDFS gồm 1 NameNode và 1 DataNode được khởi động qua Docker Compose với hệ số nhân bản dfs.replication = 1. Dữ liệu thô được nạp lên HDFS bằng các lệnh sau:')
add_code(
'''docker exec namenode hdfs dfs -mkdir -p /user/bdsp/hw3/raw
docker exec namenode hdfs dfs -put /data/ratings.csv /data/movies.csv /user/bdsp/hw3/raw/
docker exec namenode hdfs dfs -chmod -R 777 /user/bdsp
docker exec namenode hdfs dfs -ls -h /user/bdsp/hw3/raw
docker exec namenode hdfs fsck /user/bdsp/hw3/raw/ratings.csv -files -blocks -locations'''
)
add_p('Kết quả thực thi và thông tin metadata ghi nhận từ HDFS:')
add_bullet('Danh sách file (hdfs dfs -ls -h): File ratings.csv có kích thước 2.4 MB (2,483,723 bytes); file movies.csv có kích thước 482.8 KB (494,431 bytes). Quyền truy cập được gán rwxrwxrwx.')
add_bullet('Kiểm tra cấu trúc block (hdfs fsck): File ratings.csv được xác nhận trạng thái HEALTHY, được lưu trọn vẹn trong đúng 1 block duy nhất (blk_1073741825_1001, length 2,483,723 bytes < 128 MB mặc định). Hệ số nhân bản thực tế là 1, đặt tại DataNode có địa chỉ IP container 172.18.0.2:9866.')

add_h2('2.2 Kafka: Replay luồng dữ liệu đánh giá (Part 2)')
add_p('Khởi chạy 1 Kafka Broker ở chế độ KRaft (không cần Zookeeper). Tạo 2 topics với 3 partitions và replication factor = 1 theo đúng yêu cầu:')
add_code(
'''# Tạo và mô tả 2 topics
kafka-topics.sh --bootstrap-server localhost:9092 --create \\
  --topic ratings-5k --partitions 3 --replication-factor 1
kafka-topics.sh --bootstrap-server localhost:9092 --create \\
  --topic ratings-30k --partitions 3 --replication-factor 1
kafka-topics.sh --bootstrap-server localhost:9092 --describe --topic ratings-5k

# Thực thi producer đo thông lượng
python3 kafka_producer.py --topic ratings-5k --n 5000
python3 kafka_producer.py --topic ratings-30k --n 30000

# Xác thực offset các partition trên broker
kafka-get-offsets.sh --bootstrap-server localhost:9092 --topic ratings-5k
kafka-get-offsets.sh --bootstrap-server localhost:9092 --topic ratings-30k'''
)
add_p('Script kafka_producer.py đọc ratings.csv qua csv.DictReader, sử dụng userId làm key (encode utf-8) và value là chuỗi JSON. Dùng acks=1 và gọi producer.flush() trước khi kết thúc bấm giờ (time.perf_counter). Tiến hành chạy producer với N = 5,000 và N = 30,000 trên hai topic riêng biệt để tránh đếm trùng. Kết quả xác thực offset ghi nhận:')
add_bullet('Topic ratings-5k: Partition 0 = 2,227; Partition 1 = 2,409; Partition 2 = 364 (Tổng: đúng 5,000 bản ghi).')
add_bullet('Topic ratings-30k: Partition 0 = 11,850; Partition 1 = 8,657; Partition 2 = 9,493 (Tổng: đúng 30,000 bản ghi).')

add_img('part2_kafka_producer.png', 'Đo đạc thời gian và thông lượng Kafka Producer với N = 5,000 và N = 30,000 (Thực nghiệm E1).')

add_h2('2.3 Spark: Chuyển đổi và so sánh định dạng (Part 3)')
add_p('PySpark được khởi chạy ở chế độ Local mode, kết nối trực tiếp tới HDFS NameNode tại localhost:9000. Quá trình thực hiện gồm 4 script độc lập:')
add_code(
'''python3 part3_1_load.py       # Part 3.1: Load CSV từ HDFS, kiểm tra schema, đếm dòng
python3 part3_2_transform.py  # Part 3.2: Gom nhóm movieId, tính Summary, lọc >= 20, Top 10
python3 part3_3_export.py     # Part 3.3: Xuất ratings & movie_stats sang Parquet và JSON
python3 part3_4_benchmark.py  # Part 3.4: Thực nghiệm E2 đo benchmark so sánh CSV vs Parquet'''
)
add_p('Kết quả thực thi từng bước:')
add_p('1. Load CSV và Schema (part3_1_load.py): Schema ratings suy luận chính xác: userId (int), movieId (int), rating (double), timestamp (int); schema movies: movieId (int), title (string), genres (string). Tổng số dòng xác nhận đúng 100,836 ratings và 9,742 movies.')
add_p('2. Movie Summary & Top 10 (part3_2_transform.py): Gom nhóm ratings theo movieId, tính rating_count và avg_rating (làm tròn 4 số thập phân), join với movies lấy title, lọc rating_count >= 20 thu được đúng 1,297 bộ phim đạt chuẩn. Phim dẫn đầu lượt đánh giá là Forrest Gump (1994) với 329 lượt đánh giá, avg_rating: 4.1641.')
add_p('3. Xuất Curated Datasets (part3_3_export.py): Xuất thành công bảng ratings thô nén Snappy Parquet tại /user/bdsp/hw3/curated/ratings_parquet, bảng movie summary sang Parquet tại /user/bdsp/hw3/curated/movie_stats_parquet và sang 1 file JSON Lines duy nhất qua coalesce(1) tại /user/bdsp/hw3/curated/movie_stats_json.')
add_p('4. Thực nghiệm Benchmark E2 (part3_4_benchmark.py): Đo 1 lần warm-up và 3 lần timed runs cho phép gom nhóm groupBy(\'movieId\').agg(count(\'rating\')) trên CSV so với Parquet, gọi .collect() để kiểm chứng toàn vẹn kết quả.')

add_img('part3_4_benchmark.png', 'Đo đạc thời gian thực thi so sánh CSV vs Parquet và so khớp kết quả (Thực nghiệm E2).')

add_h2('2.4 MongoDB: Nạp dữ liệu và đánh chỉ mục (Part 4)')
add_p('File JSON Lines (movie_stats_json) được tải từ HDFS về máy chủ và nạp vào database bdsp_hw3, collection movie_stats thông qua công cụ mongoimport:')
add_code(
'''# Tải file JSON Lines từ HDFS về thư mục cục bộ
hdfs dfs -get /user/bdsp/hw3/curated/movie_stats_json ./movie_stats_json

# Nạp dữ liệu vào MongoDB collection movie_stats
mongoimport --db bdsp_hw3 --collection movie_stats --type json \\
  --file ./movie_stats_json/part-00000-*.json --drop'''
)
add_p('Quá trình import nạp thành công toàn bộ 1,297 documents (1297 document(s) imported successfully. 0 document(s) failed to import). Mỗi document mang cấu trúc: _id (ObjectId), movie_id (int), title (string), rating_count (int), avg_rating (double).')
add_p('Tiến hành thực nghiệm E3: Đo đạc kế hoạch truy vấn tìm kiếm phim theo movie_id = 1 trước và sau khi tạo chỉ mục B-Tree:')
add_code(
'''// 1. Trước khi tạo index:
db.movie_stats.find({ movie_id: 1 }).explain("executionStats")

// 2. Tạo index B-Tree:
db.movie_stats.createIndex({ movie_id: 1 })

// 3. Sau khi tạo index:
db.movie_stats.find({ movie_id: 1 }).explain("executionStats")'''
)

add_img('part4_mongo_explain.png', 'Kế hoạch thực thi truy vấn MongoDB trước và sau khi đánh chỉ mục B-Tree (Thực nghiệm E3).')

add_h2('2.5 PrestoDB: Truy vấn SQL trên NoSQL Collection (Part 5)')
add_p('PrestoDB được cấu hình kết nối tới MongoDB qua catalog etc/catalog/mongodb.properties (connector.name=mongodb, mongodb.seeds=mongodb:27017). Khám phá schema và thực thi câu truy vấn ANSI SQL lấy Top 10 phim có điểm trung bình cao nhất:')
add_code(
'''SHOW SCHEMAS FROM mongodb;
SHOW TABLES FROM mongodb.bdsp_hw3;
DESCRIBE mongodb.bdsp_hw3.movie_stats;

SELECT movie_id, title, rating_count, avg_rating
FROM mongodb.bdsp_hw3.movie_stats
WHERE rating_count >= 20
ORDER BY avg_rating DESC, rating_count DESC, movie_id ASC
LIMIT 10;'''
)
add_p('Kết quả ghi nhận:')
add_bullet('Cấu trúc bảng suy luận tự động: movie_id (bigint), title (varchar), rating_count (bigint), avg_rating (double).')
add_bullet('Top 3 phim điểm cao nhất: (1) ID 1104: Streetcar Named Desire, A (1951) - 20 votes, avg 4.475; (2) ID 318: Shawshank Redemption, The (1994) - 317 votes, avg 4.429; (3) ID 922: Sunset Blvd. (1950) - 27 votes, avg 4.3333.')
add_bullet('Kiểm tra chéo (Cross-check) trên MongoDB qua db.movie_stats.findOne({ movie_id: 1104 }): Kết quả trường dữ liệu và điểm trung bình khớp 100% với bảng SQL của Presto.')

add_img('part5_presto_top10.png', 'Kết quả truy vấn SQL Top 10 phim trên PrestoDB tương tác với MongoDB.')

# ----------------- SECTION 3 -----------------
add_h1('3. Experiments (Bảng tổng hợp thực nghiệm E1 – E3)')
add_p('Dưới đây là bảng tổng hợp số liệu đo đạc thực tế từ quá trình chạy trên máy:')

table = doc.add_table(rows=1, cols=4)
table.style = 'Table Grid'
table.alignment = WD_TABLE_ALIGNMENT.CENTER

hdr_cells = table.rows[0].cells
headers = ['Experiment', 'Trial / condition', 'Metric to record', 'Interpretation']
for i, h in enumerate(headers):
    hdr_cells[i].text = h
    hdr_cells[i].paragraphs[0].runs[0].bold = True
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F2F2F2"/>')
    hdr_cells[i]._tc.get_or_add_tcPr().append(shading)

row_data = [
    ('E1: Kafka producer', 
     '5,000 events\n\n30,000 events', 
     'Elapsed: 0.2472 s\nThroughput: 20,225.24 events/s\nVerified: 5,000 records\n(P0: 2227, P1: 2409, P2: 364)\n\nElapsed: 1.5284 s\nThroughput: 19,628.87 events/s\nVerified: 30,000 records\n(P0: 11850, P1: 8657, P2: 9493)', 
     'Thông lượng duy trì ổn định ở mức ~19.6k - 20.2k events/s trên giao diện loopback cục bộ. Dữ liệu được băm theo userId và phân bổ đều qua 3 partitions mà không gây nghẽn buffer hay tràn bộ nhớ.'),
    ('E2: Spark CSV vs Parquet', 
     'Warm-up + 3 timed queries per format', 
     'CSV:\n- Run 1: 0.4908 s\n- Run 2: 0.4387 s\n- Run 3: 0.4697 s\n- Median: 0.4697 s\n\nParquet:\n- Run 1: 0.2651 s\n- Run 2: 0.2983 s\n- Run 3: 0.2491 s\n- Median: 0.2651 s\n\nMatching output: True (9,724 rows)', 
     'Parquet nhanh hơn CSV ~43.5% (median 0.2651s vs 0.4697s) nhờ lưu trữ dạng cột (column projection) và nén nhị phân, tránh chi phí parse chuỗi ký tự của CSV. Kết quả tổng hợp khớp nhau 100%.'),
    ('E3: MongoDB index', 
     'Before index on movie_id\n\nAfter index on movie_id', 
     'Plan: COLLSCAN\nnReturned: 1\ntotalDocsExamined: 1297\nexecutionTimeMillis: 0 ms\n\nPlan: IXSCAN (FETCH)\nnReturned: 1\ntotalDocsExamined: 1\nexecutionTimeMillis: 0 ms', 
     'Độ chọn lọc (Selectivity): Số document cần duyệt giảm từ toàn bộ 1,297 xuống còn đúng 1 document duy nhất (tối ưu từ O(N) thành O(log N)).')
]

for exp, trial, metric, interp in row_data:
    row_cells = table.add_row().cells
    row_cells[0].text = exp
    row_cells[1].text = trial
    row_cells[2].text = metric
    row_cells[3].text = interp

add_h2('3.1 Phân tích thực nghiệm E1 (Kafka Producer Throughput)')
add_p('Kết quả thực nghiệm E1 ghi nhận thông lượng gửi dữ liệu đạt 20,225.24 events/s đối với 5,000 bản ghi và 19,628.87 events/s đối với 30,000 bản ghi. Mức thông lượng rất ổn định và cao nhờ việc tận dụng socket loopback cục bộ kết hợp với cơ chế batching ngầm của thư viện kafka-python. Kết quả kiểm tra offset trên broker chứng minh các message được phân phối đều trên cả 3 partitions dựa trên giá trị băm Murmur2 của trường userId (ở mẻ 5k: P0=2227, P1=2409, P2=364; ở mẻ 30k: P0=11850, P1=8657, P2=9493), tổng số bản ghi hoàn toàn trùng khớp với số lượng gửi đi.')

add_h2('3.2 Phân tích thực nghiệm E2 (Spark CSV vs Parquet Runtime)')
add_p('Kết quả đo lường thực nghiệm E2 cho thấy định dạng Parquet đạt thời gian trung vị (median) là 0.2651 giây, nhanh hơn đáng kể so với định dạng CSV (0.4697 giây), tương đương mức giảm ~43.5% thời gian thực thi. Sự vượt trội này đến từ cấu trúc dạng cột (columnar format) của Parquet: câu truy vấn aggregate chỉ cần quét cột movieId và rating, hoàn toàn bỏ qua các cột userId và timestamp (column pruning), kết hợp giải nén nhị phân nhanh chóng. Ngược lại, với CSV, Spark buộc phải quét toàn bộ dòng văn bản và parse chuỗi ký tự sang số trên cả 100,836 dòng. Cả hai định dạng đều cho kết quả đầu ra khớp nhau 100% (chính xác 9,724 bộ phim).')

add_h2('3.3 Phân tích thực nghiệm E3 (MongoDB Indexing & Query Plan)')
add_p('Trong thực nghiệm E3, câu truy vấn tìm kiếm đơn lẻ phim theo movie_id = 1 ban đầu phải thực hiện quét toàn bộ collection (COLLSCAN) với totalDocsExamined = 1,297 documents. Sau khi đánh chỉ mục B-Tree trên trường movie_id (createIndex({ movie_id: 1 })), cơ chế truy vấn chuyển sang duyệt cây chỉ mục (IXSCAN) kết hợp trích xuất tài liệu (FETCH), giúp totalDocsExamined giảm xuống chỉ còn đúng 1 document duy nhất. Mặc dù thời gian thực thi (executionTimeMillis) trên tập dữ liệu nhỏ 1,297 dòng đều xấp xỉ 0 ms, nhưng khi dữ liệu mở rộng quy mô lên hàng triệu bản ghi, việc sử dụng Index sẽ tránh được nguy cơ nghẽn CPU/Disk I/O và đảm bảo độ trễ truy vấn ổn định ở cấp độ O(log N).')

# ----------------- SECTION 4 -----------------
add_h1('4. Questions (Trả lời câu hỏi Q1 – Q8)')

add_h3('Q1: Distinguish logical file size, HDFS block size and replication factor. Why does this single-DataNode setup not demonstrate fault tolerance?')
add_p('Phân biệt 3 khái niệm:')
add_bullet('Logical file size (Kích thước logic): Là dung lượng dữ liệu thực tế của file khi xem trong hệ thống file (ratings.csv là 2,483,723 bytes ≈ 2.4 MB).')
add_bullet('HDFS block size (Kích thước block): Là đơn vị phân chia dữ liệu tối đa mà HDFS quản lý (thường mặc định 128 MB). Do file 2.4 MB nhỏ hơn 128 MB nên nó nằm trọn trong đúng 1 block duy nhất (blk_1073741825_1001) và chỉ chiếm đúng 2.4 MB trên đĩa chứ không chiếm hết 128 MB.')
add_bullet('Replication factor (Hệ số nhân bản): Là số lượng bản sao độc lập của mỗi block lưu trên các DataNode khác nhau (ở đây ta đặt là 1).')
add_p('Vì sao mô hình 1 DataNode không có tính chịu lỗi: HDFS đảm bảo chịu lỗi bằng cách lưu nhiều bản sao (RF >= 2 hoặc 3) trên các node vật lý riêng biệt. Khi 1 node hỏng, NameNode chuyển sang đọc từ node khác và tự sao chép bù đắp. Trong mô hình 1 DataNode với RF = 1, toàn bộ dữ liệu chỉ có đúng 1 bản lưu duy nhất; nếu DataNode này gặp sự cố (crash, lỗi ổ cứng, mất mạng), toàn bộ hệ thống mất hoàn toàn khả năng truy cập dữ liệu (Single Point of Failure - SPOF).')

add_h3('Q2: Why use userId as the Kafka key? What ordering guarantee does Kafka provide, and what guarantee does it not provide across three partitions?')
add_bullet('Lý do chọn userId làm key: Kafka băm key theo thuật toán hash partitioning (Murmur2) để xác định partition đích. Dùng userId làm key đảm bảo toàn bộ đánh giá của cùng một người dùng sẽ luôn được định tuyến vào cùng một partition duy nhất.')
add_bullet('Cam kết thứ tự của Kafka: Kafka đảm bảo thứ tự tuyệt đối (Strict FIFO Ordering) cho các message bên trong cùng một partition. Consumer đọc từ partition đó sẽ nhận được các sự kiện của một user đúng theo thứ tự thời gian chúng được gửi.')
add_bullet('Điều không đảm bảo: Kafka không đảm bảo thứ tự toàn cục giữa các partition khác nhau. Khi consumer đọc dữ liệu từ cả 3 partitions, các sự kiện giữa các user khác nhau sẽ bị đan xen ngẫu nhiên.')

add_h3('Q3: Compare the logical input record counts and the query results from CSV and Parquet. Why must these match?')
add_bullet('So sánh số lượng bản ghi và kết quả truy vấn: Cả hai định dạng CSV và Parquet đều chứa chính xác 100,836 dòng dữ liệu ratings. Kết quả câu truy vấn tổng hợp trên cả hai định dạng đều trả về chính xác 9,724 dòng kết quả (đếm số ratings theo movieId), và nội dung các dòng dữ liệu hoàn toàn trùng khớp (matching = True).')
add_bullet('Vì sao kết quả bắt buộc phải khớp nhau: Parquet chỉ là một định dạng lưu trữ vật lý dạng cột có nén (columnar, compressed binary format) được chuyển đổi nguyên vẹn từ dữ liệu CSV ban đầu. Quá trình chuyển đổi định dạng là một phép biến đổi cấu trúc không mất mát (lossless transformation), giữ nguyên toàn bộ giá trị dữ liệu và ngữ nghĩa lược đồ (schema). Do đó, khi áp dụng cùng một logic tính toán tổng hợp tất định (deterministic aggregation) trên cùng một tập dữ liệu logic, kết quả trả về bắt buộc phải giống hệt nhau, kiểm chứng tính toàn vẹn dữ liệu (data integrity) của pipeline ETL.')

add_h3('Q4: Explain your measured runtime results. Do not claim that Parquet is always faster: consider schema inference, caching, Spark startup and this small dataset.')
add_p('Giải thích thời gian thực thi đo được: Trong thực nghiệm, Parquet đạt median 0.2651s, nhanh hơn CSV (0.4697s). Ưu thế này đến từ việc Parquet chỉ cần đọc 2 cột liên quan (movieId, rating), bỏ qua các cột còn lại (column projection) và giải nén nhị phân trực tiếp. Ngược lại, CSV yêu cầu Spark phải quét tuần tự toàn bộ file text và parse chuỗi ký tự sang kiểu số cho 100,836 dòng.')
add_p('Vì sao không thể khẳng định Parquet luôn nhanh hơn trong mọi tình huống (đặc biệt với dataset nhỏ ~2.4 MB):')
add_p('1. Chi phí khởi tạo và metadata: Thời gian khởi động JVM/Spark context và phân bổ task (~0.2-0.3s) chiếm tỷ trọng lớn hơn thời gian quét I/O thực tế. Parquet có cấu trúc footer metadata và dictionary phức tạp; việc đọc metadata này có thể tạo overhead đáng kể trên các file siêu nhỏ.')
add_p('2. Bộ nhớ đệm hệ điều hành (OS Cache): Với dữ liệu chỉ vài MB, sau lần warm-up đầu tiên, toàn bộ file CSV có thể nằm trọn trong RAM cache của hệ điều hành, giúp các lần đọc sau diễn ra rất nhanh. Ưu thế vượt trội thực sự của Parquet chỉ thể hiện rõ ràng khi quy mô dữ liệu mở rộng lên hàng triệu/hàng tỷ bản ghi trên nhiều node phân tán.')

add_h3('Q5: What changes in the execution plan and totalDocsExamined? Explain why a selective lookup benefits from an index even if elapsed time changes very little.')
add_p('Thay đổi trong execution plan và totalDocsExamined:')
add_bullet('Trước khi tạo index: Kế hoạch thực thi là COLLSCAN (Collection Scan). MongoDB buộc phải duyệt tuần tự qua toàn bộ 1,297 documents trong collection (totalDocsExamined = 1,297) để tìm ra 1 bản ghi khớp điều kiện (nReturned = 1).')
add_bullet('Sau khi tạo index: Kế hoạch thực thi chuyển sang giai đoạn kép gồm IXSCAN (Index Scan) duyệt trên cây B-Tree và FETCH để lấy document thực tế từ vùng nhớ. Số tài liệu phải kiểm tra giảm xuống còn đúng 1 (totalDocsExamined = 1).')
add_p('Vì sao truy vấn chọn lọc (selective lookup) rất cần index dù thời gian ít thay đổi: Trên tập dữ liệu nhỏ (1,297 documents), toàn bộ dữ liệu nằm trọn trong RAM cache và CPU duyệt tuần tự chỉ mất chưa đầy 1 mili-giây (0 ms), khiến thời gian đo đạc hầu như không khác biệt. Tuy nhiên, trong môi trường sản xuất thực tế với hàng chục triệu/hàng tỷ documents:')
add_p('1. COLLSCAN có độ phức tạp thuật toán O(N), dẫn đến tiêu tốn băng thông I/O đĩa cực lớn, làm nghẽn CPU và chặn các truy vấn đồng thời khác, dễ gây sập cụm database.')
add_p('2. IXSCAN có độ phức tạp thuật toán O(log N), cho phép nhảy thẳng tới vị trí con trỏ dữ liệu mà không cần duyệt dữ liệu thừa, giữ thời gian đáp ứng luôn ở mức mili-giây bất kể kích thước bảng dữ liệu mở rộng.')

add_h3('Q6: Does Presto copy the entire MongoDB collection into its own permanent storage? Describe the roles of Presto (query engine), MongoDB (data source) and the connector.')
add_p('Presto không sao chép dữ liệu vào storage vĩnh viễn của nó: Presto là một hệ thống Stateless Distributed Query Execution Engine hoạt động hoàn toàn trên bộ nhớ RAM, không tích hợp cơ chế lưu trữ bền vững (no built-in persistent storage). Toàn bộ dữ liệu được nạp vào RAM theo từng đợt (in-memory pages/splits) phục vụ tính toán và giải phóng ngay sau khi câu truy vấn kết thúc.')
add_p('Vai trò của từng thành phần:')
add_p('1. Presto (Query Engine): Tiếp nhận câu lệnh ANSI SQL từ người dùng, biên dịch và tối ưu hóa cây kế hoạch truy vấn phân tán (logical/physical query plans), điều phối các task tính toán, lọc, sắp xếp (ORDER BY), gom nhóm trên bộ nhớ và trả về bảng kết quả.')
add_p('2. MongoDB (Data Source): Đóng vai trò là Persistent Storage (kho lưu trữ bền vững) lưu trữ tài liệu BSON trên đĩa thông qua WiredTiger engine. MongoDB chịu trách nhiệm đọc dữ liệu gốc, quản lý chỉ mục B-Tree và thực hiện các phép lọc cơ bản (predicate pushdown) nếu connector hỗ trợ.')
add_p('3. MongoDB Connector: Đóng vai trò là cầu nối trung gian (SPI layer) biên dịch các yêu cầu phân tách dữ liệu (splits) của Presto thành các truy vấn MongoDB tương ứng, ánh xạ lược đồ linh hoạt của Document NoSQL sang cấu trúc bảng SQL (schema discovery/mapping), sau đó stream các document qua mạng dưới dạng các batch nhị phân vào bộ nhớ của Presto.')

add_h3('Q7: Suppose you rerun the JSON import without clearing the MongoDB collection or using idempotent upserts. What can go wrong? Propose a practical way to make the import repeatable.')
add_p('Rủi ro khi rerun lệnh import mà không xóa dữ liệu cũ hoặc không dùng idempotent upsert:')
add_p('1. Trùng lặp dữ liệu (Duplicate Records): Do file JSON Lines xuất từ Spark không chỉ định trường _id, mongoimport sẽ tự động gán một ObjectId mới cho từng dòng. Việc chạy lại sẽ chèn thêm 1,297 documents mới vào collection, nâng tổng số lên 2,594 documents. Các bộ phim bị nhân đôi sẽ làm sai lệch hoàn toàn kết quả thống kê của Presto (ví dụ: các hàm COUNT, AVG, SUM đều bị sai lệch).')
add_p('2. Lỗi trùng khóa chính (Duplicate Key Error): Trong trường hợp file JSON có chứa trường _id cố định, việc chạy lại lệnh chèn thông thường (insert) sẽ gặp lỗi vi phạm ràng buộc duy nhất (E11000 duplicate key error on _id), khiến tiến trình import bị ngắt quãng giữa chừng hoặc tạo ra trạng thái dữ liệu dở dang (partial inconsistent state).')
add_p('Giải pháp thực tế để đảm bảo tính lặp lại (Idempotent / Repeatable Import):')
add_bullet('Giải pháp 1 (Dùng cờ --drop): Luôn chỉ định cờ --drop trong lệnh mongoimport (ví dụ: mongoimport --drop ...). Cờ này đảm bảo xóa sạch collection hiện tại trước khi nạp dữ liệu mới, đưa database về trạng thái sạch sẽ.')
add_bullet('Giải pháp 2 (Dùng chế độ Upsert): Thiết lập chỉ mục duy nhất (unique index) trên trường định danh nghiệp vụ: db.movie_stats.createIndex({ movie_id: 1 }, { unique: true }). Khi nạp dữ liệu, sử dụng cờ: mongoimport --mode=upsert --upsertFields=movie_id ... Khi đó, nếu bản ghi đã tồn tại, mongoimport sẽ cập nhật (update) thay vì chèn trùng lặp, đảm bảo chạy bao nhiêu lần thì kết quả cuối cùng vẫn không thay đổi.')

add_h3('Q8: Compare the five technologies by their roles in this homework. Which components provide durable storage, message transport, computation and interactive querying? Identify one important limitation of this simplified single-machine deployment.')
add_p('So sánh vai trò của 5 công nghệ trong bài tập:')
add_bullet('Durable Storage (Lưu trữ bền vững): HDFS lưu trữ phân tán dữ liệu thô (raw CSV) và các tập dữ liệu trung gian chuẩn hóa (curated Parquet/JSON) trên hệ thống file phân tán theo các block lớn. MongoDB lưu trữ bền vững dữ liệu tài liệu NoSQL có chỉ mục, tối ưu hóa cho việc phục vụ truy vấn tra cứu trực tiếp theo khóa (point lookups) và các ứng dụng backend.')
add_bullet('Message Transport (Truyền tải thông điệp / Streaming): Apache Kafka là nền tảng luân chuyển dữ liệu sự kiện phân tán thông lượng cao, cung cấp cơ chế hàng đợi pub/sub có phân vùng (partitioned log) tách rời nhà sản xuất (producer) và người tiêu dùng (consumer).')
add_bullet('Computation / Batch Processing (Tính toán / Xử lý phân tán): Apache Spark (PySpark) là động cơ tính toán phân tán trên bộ nhớ RAM chịu trách nhiệm nạp, biến đổi cấu trúc (ETL), join giữa các bảng, và thực hiện các phép toán tổng hợp (GroupBy/Aggregation) quy mô lớn.')
add_bullet('Interactive Querying (Truy vấn tương tác): PrestoDB là động cơ truy vấn MPP SQL phân tán cho phép người dùng chạy SQL tương tác với độ trễ thấp trực tiếp trên nhiều nguồn dữ liệu không đồng nhất (heterogeneous storage) mà không cần di dời dữ liệu.')
add_p('Hạn chế quan trọng nhất của kiến trúc triển khai đơn máy (Single-Machine Deployment):')
add_bullet('Điểm yếu chí tử (Single Point of Failure - SPOF) & Không có tính chịu lỗi thực thụ: Cả 5 dịch vụ đều chạy trên cùng một máy chủ vật lý. Nếu máy chủ này gặp sự cố phần cứng (cháy nổ, hỏng ổ SSD, mất nguồn), toàn bộ hệ thống bị tê liệt hoàn toàn.')
add_bullet('Cạnh tranh tài nguyên khốc liệt (Resource Contention): Cả 4 JVM phân tán (Hadoop NameNode/DataNode, Kafka, Spark, Presto) cùng với MongoDB wiredTiger engine cùng tranh chấp 16 GB RAM và 8 core CPU trên cùng một bus bộ nhớ và ổ đĩa, dẫn đến hiện tượng tráo đổi bộ nhớ ảo (swap) và nghẽn I/O khi khối lượng dữ liệu thực tế mở rộng.')

# ----------------- SECTION 5 -----------------
add_h1('5. Reproducibility Note (Hướng dẫn Tái hiện Thực nghiệm)')
add_p('Để tái lập toàn bộ kết quả thực nghiệm trong báo cáo, trước tiên khởi động các container Docker bằng lệnh docker compose up -d namenode datanode. Dọn dẹp dữ liệu cũ trên HDFS bằng lệnh hdfs dfs -rm -r -f /user/bdsp/hw3 và tạo lại thư mục /user/bdsp/hw3/raw. Nạp lại hai file ratings.csv và movies.csv từ thư mục mount /data. Đối với Kafka, thực hiện xóa và tạo mới hai topics ratings-5k và ratings-30k bằng kafka-topics.sh với cờ --delete rồi --create để đưa offset về 0 trước khi chạy lại script kafka_producer.py. Đối với MongoDB, sử dụng lệnh mongoimport --drop để làm sạch collection movie_stats trước khi nạp dữ liệu. Cuối cùng, thực thi script PySpark và truy vấn kiểm tra trên Presto CLI. Toàn bộ quy trình này đảm bảo môi trường đo đạc độc lập, không bị ảnh hưởng bởi dữ liệu rác hay caching từ các lần chạy trước.')

docx_path = os.path.join(script_dir, 'HW3_Report.docx')
doc.save(docx_path)
print(f'Successfully updated: {docx_path}')
