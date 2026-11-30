import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()

# Page Margins: 0.75 inch everywhere like HW2
for s in doc.sections:
    s.top_margin = Inches(0.75)
    s.bottom_margin = Inches(0.75)
    s.left_margin = Inches(0.75)
    s.right_margin = Inches(0.75)

# Normal Style
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(11)
style.font.color.rgb = RGBColor(0, 0, 0)
style.paragraph_format.line_spacing = 1.15
style.paragraph_format.space_after = Pt(4)

def add_header(title):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(15)
    run.font.name = 'Times New Roman'
    p.paragraph_format.space_after = Pt(6)

def add_meta(label, val='____________________'):
    p = doc.add_paragraph()
    r1 = p.add_run(label + ': ')
    r1.bold = True
    p.add_run(val)
    p.paragraph_format.space_after = Pt(2)

def add_h1(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor(0, 32, 96)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)

def add_h2(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11.5)
    run.font.color.rgb = RGBColor(31, 78, 121)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)

def add_p(text, italic=False, bold=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.italic = italic
    run.bold = bold
    return p

def add_placeholder(desc):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.2)
    run = p.add_run(f'[{desc}]')
    run.italic = True
    run.font.color.rgb = RGBColor(120, 120, 120)

def add_img_placeholder(caption):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f'Hình: {caption}')
    run.italic = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(80, 80, 80)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(6)

# Title & Metadata
add_header('BÁO CÁO BÀI TẬP 3: A SMALL DATA PIPELINE WITH HDFS, KAFKA, SPARK, NOSQL AND PRESTO')
add_meta('Họ và tên')
add_meta('MSSV')
add_meta('Môn học', 'Big Data Platforms and Processing')
add_meta('Ngày nộp', 'Tháng 11 / 2026')

# 1. Environment and Data
add_h1('1. Environment and Data (Môi trường và Dữ liệu)')
add_h2('1.1 Thông số môi trường máy chủ (Host Hardware & OS)')
add_placeholder('Điền thông số phần cứng: CPU (vd: Intel Core i5/i7/AMD...), RAM (vd: 16 GB), Hệ điều hành (Windows 11 / WSL2 / Ubuntu)...')

add_h2('1.2 Phiên bản các thành phần chính (Software Versions)')
add_placeholder('Liệt kê phiên bản: Docker Desktop, Hadoop/HDFS, Kafka KRaft, Apache Spark, MongoDB, PrestoDB, Python...')

add_h2('1.3 Sơ đồ kiến trúc Pipeline (Architecture Diagram)')
add_placeholder('Mô tả luồng dữ liệu: CSV -> HDFS (/user/bdsp/hw3/raw) -> Kafka Producer -> PySpark -> HDFS (Parquet/JSON) -> MongoDB -> Presto SQL')
add_img_placeholder('Sơ đồ kiến trúc luồng dữ liệu Data Pipeline của Homework 3')

add_h2('1.4 Kiểm tra tập dữ liệu ban đầu (MovieLens Latest Small)')
add_placeholder('Xác nhận số lượng bản ghi: ratings.csv có 100,836 dòng dữ liệu (loại trừ header); movies.csv có 9,742 phim. Chụp ảnh 5 dòng đầu của mỗi file.')
add_img_placeholder('Kiểm tra 5 dòng đầu tiên của ratings.csv và movies.csv')

# 2. Implementation
add_h1('2. Implementation (Quá trình triển khai chi tiết)')
add_h2('2.1 HDFS: Khởi tạo cụm và lưu trữ dữ liệu thô (Part 1)')
add_placeholder('Ghi lại các lệnh: hdfs dfs -mkdir, hdfs dfs -put, hdfs dfs -ls -h, hdfs dfs -du -h, hdfs fsck... Ghi nhận logical file size, replication factor và số block thực tế.')
add_img_placeholder('Kiểm tra trạng thái NameNode/DataNode và kết quả lệnh hdfs fsck')

add_h2('2.2 Kafka: Replay luồng dữ liệu đánh giá (Part 2)')
add_placeholder('Lệnh tạo topic ratings-5k và ratings-30k (3 partitions, RF=1). Code kafka_producer.py (sử dụng userId làm key, value JSON, flush). Kết quả đo throughput và verified count.')
add_img_placeholder('Kết quả tạo topic Kafka và thực thi gửi 5k / 30k events')

add_h2('2.3 Spark: Chuyển đổi và xuất dữ liệu (Part 3)')
add_placeholder('Code PySpark: load CSV từ HDFS, tính movie summary (count, avg_rating làm tròn 4 chữ số, join movies, filter rating_count >= 20, sort). Xuất Parquet ratings thô và Parquet/JSON summary lên HDFS.')
add_img_placeholder('Schema, kết quả Top 10 phim theo rating_count và danh sách file xuất trên HDFS')

add_h2('2.4 MongoDB: Nạp dữ liệu và đánh chỉ mục (Part 4)')
add_placeholder('Lệnh mongoimport file part-*.json vào db bdsp_hw3, collection movie_stats. Kiểm tra số lượng document và kiểu dữ liệu. Kết quả explain("executionStats") trước và sau khi đánh index movie_id.')
add_img_placeholder('Kết quả import dữ liệu vào MongoDB và kiểm tra document')

add_h2('2.5 PrestoDB: Truy vấn SQL trên NoSQL Collection (Part 5)')
add_placeholder('Cấu hình etc/catalog/mongodb.properties. Lệnh SHOW SCHEMAS, SHOW TABLES, DESCRIBE trên Presto CLI. Viết câu lệnh SQL lấy Top 10 phim avg_rating cao nhất (rating_count >= 20, tie-breaker) và so khớp với MongoDB.')
add_img_placeholder('Kết quả truy vấn SQL trên Presto CLI và so khớp top 3 phim với MongoDB')

# 3. Experiments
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
     'Elapsed: ___ s | Throughput: ___ events/s | Verified count: 5,000\n\nElapsed: ___ s | Throughput: ___ events/s | Verified count: 30,000', 
     'Thông lượng (events/s) thay đổi thế nào giữa batch nhỏ và lớn? Ảnh hưởng của chi phí kết nối/khởi tạo ban đầu (local overhead).'),
    ('E2: Spark CSV vs Parquet', 
     'Warm-up + 3 timed queries per format', 
     'CSV:\n- Run 1: ___ s, Run 2: ___ s, Run 3: ___ s\n- Median: ___ s\n\nParquet:\n- Run 1: ___ s, Run 2: ___ s, Run 3: ___ s\n- Median: ___ s\n\nMatching aggregate output: Khớp hoàn toàn', 
     'So sánh định dạng dòng (CSV) vs định dạng cột (Parquet). Ảnh hưởng của JVM startup, schema inference và kích thước dữ liệu nhỏ.'),
    ('E3: MongoDB index', 
     'Before index on movie_id\n\nAfter index on movie_id', 
     'Plan: COLLSCAN\nnReturned: 1 | totalDocsExamined: ___\nexecutionTimeMillis: ___ ms\n\nPlan: IXSCAN\nnReturned: 1 | totalDocsExamined: 1\nexecutionTimeMillis: ___ ms', 
     'Độ chọn lọc (Selectivity): So sánh quét toàn bộ collection (COLLSCAN) với truy xuất qua B-Tree Index (IXSCAN).')
]

for exp, cond, metric, interp in row_data:
    row_cells = table.add_row().cells
    row_cells[0].text = exp
    row_cells[0].paragraphs[0].runs[0].bold = True
    row_cells[1].text = cond
    row_cells[2].text = metric
    row_cells[3].text = interp

add_h2('3.1 Phân tích thực nghiệm E1 (Kafka Producer Throughput)')
add_placeholder('Nhận xét số liệu: so sánh tốc độ gửi giữa 5k và 30k events, giải thích hiện tượng overhead...')

add_h2('3.2 Phân tích thực nghiệm E2 (Spark CSV vs Parquet Runtime)')
add_placeholder('Nhận xét số liệu: so sánh thời gian truy vấn giữa CSV và Parquet, giải thích vì sao Parquet có thể không nhanh vượt trội trên tập dữ liệu nhỏ...')

add_h2('3.3 Phân tích thực nghiệm E3 (MongoDB Indexing & Query Plan)')
add_placeholder('Nhận xét số liệu: giải thích sự giảm số lượng document phải duyệt từ toàn bộ xuống đúng 1 document...')

# 4. Questions
add_h1('4. Questions (Trả lời câu hỏi Q1 – Q8)')

questions = [
    ('Q1', 'Distinguish logical file size, HDFS block size and replication factor. Why does this single-DataNode setup not demonstrate fault tolerance?',
     'Phân biệt kích thước logic (dung lượng file thực tế), HDFS block size (đơn vị phân chia tối đa của block, thường 128MB) và replication factor (hệ số sao lưu). Giải thích vì sao hệ thống 1 DataNode không có tính chịu lỗi (nếu DataNode hỏng thì toàn bộ dữ liệu mất khả năng truy cập, không có node bản sao để phục hồi).'),
    ('Q2', 'Why use userId as the Kafka key? What ordering guarantee does Kafka provide, and what guarantee does it not provide across three partitions?',
     'Giải thích lý do dùng userId làm key (đảm bảo tất cả sự kiện của cùng 1 user luôn đi vào cùng 1 partition). Nêu cam kết thứ tự: Kafka đảm bảo thứ tự tuyệt đối (strict FIFO ordering) bên trong một partition, nhưng KHÔNG đảm bảo thứ tự giữa các partition khác nhau.'),
    ('Q3', 'Compare the logical input record counts and the query results from CSV and Parquet. Why must these match?',
     'So sánh số dòng và kết quả aggregate. Giải thích vì sao chúng phải hoàn toàn khớp nhau (Parquet chỉ là định dạng lưu trữ cột nén, không làm thay đổi bản chất dữ liệu logic gốc; kiểm chứng tính toàn vẹn của pipeline ETL).'),
    ('Q4', 'Explain your measured runtime results. Do not claim that Parquet is always faster: consider schema inference, caching, Spark startup and this small dataset.',
     'Giải thích thời gian chạy: Trên tập dữ liệu nhỏ (~100k dòng), thời gian khởi tạo JVM/Spark context và I/O metadata chiếm tỉ trọng lớn so với thời gian scan dữ liệu; CSV có thể nhanh hơn nếu không tốn công parse metadata phức tạp hoặc do OS caching, chứng minh Parquet chỉ phát huy ưu thế vượt trội khi dữ liệu lớn.'),
    ('Q5', 'What changes in the execution plan and totalDocsExamined? Explain why a selective lookup benefits from an index even if elapsed time changes very little.',
     'Kế hoạch chuyển từ COLLSCAN sang IXSCAN, totalDocsExamined giảm từ N xuống 1. Giải thích vì sao tìm kiếm đơn lẻ (selective lookup) rất cần index: Trên tập dữ liệu nhỏ thời gian có thể chỉ chênh lệch vài mili-giây, nhưng khi dữ liệu scale lên hàng triệu bản ghi, IXSCAN giữ độ phức tạp O(log N) trong khi COLLSCAN là O(N) gây sập hệ thống.'),
    ('Q6', 'Does Presto copy the entire MongoDB collection into its own permanent storage? Describe the roles of Presto (query engine), MongoDB (data source) and the connector.',
     'Presto KHÔNG sao chép dữ liệu vào storage vĩnh viễn của nó. Presto là Stateless Distributed Query Engine (xử lý truy vấn trên RAM). MongoDB là Persistent Data Store (lưu trữ và xử lý truy vấn cục bộ). Connector là cầu nối biên dịch Presto SQL thành MongoDB queries, nạp dữ liệu vào bộ nhớ của Presto theo từng batch.'),
    ('Q7', 'Suppose you rerun the JSON import without clearing the MongoDB collection or using idempotent upserts. What can go wrong? Propose a practical way to make the import repeatable.',
     'Rủi ro: Nhân đôi dữ liệu (duplicate records) nếu _id được tự động sinh, hoặc lỗi trùng khóa chính (duplicate key error on _id) nếu _id giữ nguyên, dẫn đến kết quả phân tích thống kê bị sai lệch. Giải pháp: Dùng cờ --drop trong mongoimport để xóa collection trước khi import lại, hoặc dùng chế độ --mode=upsert với trường khóa chính movie_id để đảm bảo tính idempotent.'),
    ('Q8', 'Compare the five technologies by their roles in this homework. Which components provide durable storage, message transport, computation and interactive querying? Identify one important limitation of this simplified single-machine deployment.',
     'Phân loại vai trò: Durable storage (HDFS, MongoDB), Message transport (Kafka), Computation/Batch processing (Spark), Interactive querying (Presto). Hạn chế lớn nhất của single-machine: Single Point of Failure (SPOF) - không có tính sẵn sàng cao (High Availability), không tận dụng được sức mạnh tính toán và lưu trữ phân tán thực thụ, cạnh tranh tài nguyên (CPU/RAM) giữa các dịch vụ.')
]

for q_id, q_eng, q_hint in questions:
    p = doc.add_paragraph()
    r = p.add_run(f'{q_id}: {q_eng}')
    r.bold = True
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    add_placeholder(f'Gợi ý trả lời & nội dung (3-6 câu): {q_hint}')

# 5. Reproducibility Note
add_h1('5. Reproducibility Note (Hướng dẫn Tái hiện Thực nghiệm)')
add_placeholder('Viết 1 đoạn văn 100–150 từ: Hướng dẫn cách tạo lại các input, lệnh xóa/reset Kafka topics, lệnh dọn dẹp HDFS /user/bdsp/hw3, drop collection trong MongoDB và thứ tự chạy lại các script đo lường để đảm bảo bất kỳ ai cũng có thể tái lập được kết quả thực nghiệm tương tự.')

import os
script_dir = os.path.dirname(os.path.abspath(__file__))
doc.save(os.path.join(script_dir, 'HW3_Report_Template.docx'))
print('DONE: Created HW3_Report_Template.docx')
