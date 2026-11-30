# BÁO CÁO BÀI TẬP 3: A SMALL DATA PIPELINE WITH HDFS, KAFKA, SPARK, NOSQL AND PRESTO

* **Họ và tên:** ____________________
* **MSSV:** ____________________
* **Môn học:** Big Data Platforms and Processing
* **Ngày nộp:** Tháng 11 / 2026

---

## 1. Environment and Data (Môi trường và Dữ liệu)

### 1.1 Thông số môi trường máy chủ (Host Hardware & OS)
* **CPU:** [Ví dụ: Intel Core i7-12700H / AMD Ryzen 7...]
* **RAM:** [Ví dụ: 16 GB DDR4/DDR5]
* **Hệ điều hành:** [Ví dụ: Windows 11 Home / WSL2 Ubuntu 22.04 / Linux]
* **Ổ cứng:** [Ví dụ: SSD NVMe 512GB (trống ~100GB)]

### 1.2 Phiên bản các thành phần chính (Software Versions)
* **Docker Desktop:** [Ví dụ: v4.x / Engine 24.x]
* **Hadoop / HDFS:** [Ví dụ: Apache Hadoop 3.3.6 / 3.2.1]
* **Apache Kafka:** [Ví dụ: Kafka 3.9 (KRaft mode)]
* **Apache Spark:** [Ví dụ: PySpark 3.5.x]
* **MongoDB:** [Ví dụ: MongoDB 7.0 / 6.0]
* **PrestoDB:** [Ví dụ: Presto 0.285+]
* **Python:** [Ví dụ: Python 3.11.x]

### 1.3 Sơ đồ kiến trúc Pipeline (Architecture Diagram)
```
+--------------------+        +-----------------------+        +---------------------------+
|  MovieLens Dataset |  --->  | HDFS: Raw CSV Storage |  --->  | Spark (PySpark Local)     |
| (ratings, movies)  |        | /user/bdsp/hw3/raw    |        | - Aggregate (count, avg)  |
+--------------------+        +-----------------------+        | - Export Parquet & JSON   |
                                                               +-------------+-------------+
                                                                             |
      +----------------------------------------------------------------------+
      v
+--------------------------+        +-----------------------+        +-----------------------+
|  HDFS: Curated Output    |  --->  | MongoDB (NoSQL)       |  <---  | PrestoDB              |
|  - ratings_parquet       |        | DB: bdsp_hw3          |        | - Query via SQL       |
|  - movie_stats (JSON)    |        | Coll: movie_stats     |        | - MongoDB Connector   |
+--------------------------+        +-----------------------+        +-----------------------+

                                    +-----------------------+
                                    | Kafka (KRaft Broker)  |
(Replay Stream Experiment)  <---    | - ratings-5k          |
                                    | - ratings-30k         |
                                    +-----------------------+
```
*(Hình: Sơ đồ kiến trúc luồng dữ liệu Data Pipeline của Homework 3)*

### 1.4 Kiểm tra tập dữ liệu ban đầu (Dataset Initial Check)
* Dataset: `ml-latest-small.zip`
* **Xác nhận số lượng bản ghi:**
  * `ratings.csv`: **100,836** bản ghi dữ liệu (không tính dòng tiêu đề/header).
  * `movies.csv`: **9,742** bộ phim.
* **5 dòng đầu tiên của `ratings.csv` và `movies.csv`:**
```
[Chèn ảnh hoặc text 5 dòng đầu của ratings.csv và movies.csv]
```

---

## 2. Implementation (Quá trình triển khai chi tiết)

### 2.1 HDFS: Khởi tạo cụm và lưu trữ dữ liệu thô (Part 1)
* Cấu hình HDFS 1 NameNode + 1 DataNode với `dfs.replication = 1`.
* Các lệnh thực thi trên HDFS:
```bash
hdfs dfs -mkdir -p /user/bdsp/hw3/raw
hdfs dfs -put ratings.csv movies.csv /user/bdsp/hw3/raw/
hdfs dfs -ls -h /user/bdsp/hw3/raw
hdfs dfs -du -h /user/bdsp/hw3/raw
hdfs fsck /user/bdsp/hw3/raw/ratings.csv -files -blocks -locations
```
* **Thông số ghi nhận từ lệnh fsck:**
  * Logical file size: `... MB`
  * Replication factor: `1`
  * Số lượng HDFS blocks thực tế: `... block(s)`
*(Hình: Trạng thái NameNode/DataNode và kết quả lệnh hdfs fsck)*

### 2.2 Kafka: Replay luồng dữ liệu đánh giá (Part 2)
* Khởi chạy Kafka KRaft broker (không cần Zookeeper).
* Tạo 2 topics với 3 partitions và replication-factor = 1:
```bash
kafka-topics.sh --bootstrap-server localhost:9092 --create --topic ratings-5k --partitions 3 --replication-factor 1
kafka-topics.sh --bootstrap-server localhost:9092 --create --topic ratings-30k --partitions 3 --replication-factor 1
```
* Tóm tắt script `kafka_producer.py`:
  * Đọc `ratings.csv` qua `csv.DictReader`.
  * Gửi dữ liệu: `key=str(row["userId"]).encode()`, `value=json.dumps(row).encode()`.
  * Bấm giờ, gọi `producer.flush()` trước khi kết thúc đo.
*(Hình: Kết quả tạo topic Kafka và thực thi gửi 5k / 30k events)*

### 2.3 Spark: Chuyển đổi và xuất dữ liệu (Part 3)
* PySpark chạy ở chế độ local.
* Đọc CSV từ HDFS với `header=True` và `inferSchema=True`.
* Tính toán summary: gom nhóm theo `movieId`, tính `rating_count`, tính `avg_rating` (làm tròn 4 số thập phân), join với `movies.csv`, lọc `rating_count >= 20`.
* Xuất dữ liệu:
  * Raw ratings: xuất sang Parquet tại `/user/bdsp/hw3/curated/ratings_parquet`.
  * Movie stats: xuất sang Parquet và JSON Lines (`coalesce(1)`).
*(Hình: Schema, kết quả Top 10 phim theo rating_count và danh sách file xuất trên HDFS)*

### 2.4 MongoDB: Nạp dữ liệu và đánh chỉ mục (Part 4)
* Tải file JSON Lines từ HDFS về máy và import bằng `mongoimport`:
```bash
hdfs dfs -get /user/bdsp/hw3/curated/movie_stats_json ./movie_stats_json
mongoimport --db bdsp_hw3 --collection movie_stats --type json --file ./movie_stats_json/part-00000-*.json
```
* Kiểm tra số lượng document và cấu trúc trường.
* Kiểm tra hiệu năng trước và sau khi đánh index `movie_id`:
```javascript
// Trước khi tạo index:
db.movie_stats.find({ movie_id: 1 }).explain("executionStats")

// Tạo index:
db.movie_stats.createIndex({ movie_id: 1 })

// Sau khi tạo index:
db.movie_stats.find({ movie_id: 1 }).explain("executionStats")
```
*(Hình: Kết quả mongoimport và output lệnh explain trước/sau khi tạo index)*

### 2.5 PrestoDB: Truy vấn SQL trên NoSQL Collection (Part 5)
* Tạo cấu hình catalog `etc/catalog/mongodb.properties`:
```properties
connector.name=mongodb
mongodb.seeds=mongodb:27017
```
* Kiểm tra qua Presto CLI:
```sql
SHOW SCHEMAS FROM mongodb;
SHOW TABLES FROM mongodb.bdsp_hw3;
DESCRIBE mongodb.bdsp_hw3.movie_stats;
```
* Câu lệnh SQL lấy Top 10 phim có `avg_rating` cao nhất (`rating_count >= 20`):
```sql
SELECT movie_id, title, rating_count, avg_rating
FROM mongodb.bdsp_hw3.movie_stats
WHERE rating_count >= 20
ORDER BY avg_rating DESC, rating_count DESC, movie_id ASC
LIMIT 10;
```
*(Hình: Kết quả truy vấn SQL trên Presto CLI và so khớp top 3 phim với MongoDB)*

---

## 3. Experiments (Bảng tổng hợp thực nghiệm E1 – E3)

| Experiment | Trial / condition | Metric to record | Interpretation |
| :--- | :--- | :--- | :--- |
| **E1: Kafka producer** | **5,000 events**<br><br>**30,000 events** | Elapsed: `___ s`<br>Throughput: `___ events/s`<br>Verified count: `5,000`<br><br>Elapsed: `___ s`<br>Throughput: `___ events/s`<br>Verified count: `30,000` | Thông lượng (Throughput) thay đổi thế nào theo batch size? Chi phí cố định khởi tạo ban đầu (local overhead). |
| **E2: Spark CSV vs Parquet** | Warm-up + 3 timed queries per format | **CSV:**<br>- Run 1: `___ s`<br>- Run 2: `___ s`<br>- Run 3: `___ s`<br>- Median: `___ s`<br><br>**Parquet:**<br>- Run 1: `___ s`<br>- Run 2: `___ s`<br>- Run 3: `___ s`<br>- Median: `___ s`<br><br>Matching aggregate output: `True` | So sánh định dạng dòng (CSV) vs định dạng cột (Parquet). Ảnh hưởng của JVM startup, schema inference và kích thước dữ liệu nhỏ. |
| **E3: MongoDB index** | **Before index on movie_id**<br><br>**After index on movie_id** | Plan: `COLLSCAN`<br>nReturned: `1`<br>totalDocsExamined: `___`<br>executionTimeMillis: `___ ms`<br><br>Plan: `IXSCAN`<br>nReturned: `1`<br>totalDocsExamined: `1`<br>executionTimeMillis: `___ ms` | Độ chọn lọc (Selectivity): So sánh quét toàn bộ collection (COLLSCAN) với truy xuất qua B-Tree Index (IXSCAN). |

### 3.1 Phân tích thực nghiệm E1 (Kafka Producer Throughput)
* [Nhận xét số liệu: so sánh tốc độ gửi giữa 5k và 30k events, giải thích hiện tượng overhead...]

### 3.2 Phân tích thực nghiệm E2 (Spark CSV vs Parquet Runtime)
* [Nhận xét số liệu: so sánh thời gian truy vấn giữa CSV và Parquet, giải thích vì sao Parquet có thể không nhanh vượt trội trên tập dữ liệu nhỏ...]

### 3.3 Phân tích thực nghiệm E3 (MongoDB Indexing & Query Plan)
* [Nhận xét số liệu: giải thích sự giảm số lượng document phải duyệt từ toàn bộ xuống đúng 1 document...]

---

## 4. Questions (Trả lời câu hỏi Q1 – Q8)

### Q1: Distinguish logical file size, HDFS block size and replication factor. Why does this single-DataNode setup not demonstrate fault tolerance?
* **Trả lời:**
  * **Logical file size:** Kích thước thực tế của file dữ liệu khi xem trong hệ điều hành (ví dụ `ratings.csv` khoảng 2.4 MB).
  * **HDFS block size:** Kích thước khối phân chia tối đa trong HDFS (mặc định là 128 MB). Một file lớn sẽ được chia nhỏ thành các block có kích thước tối đa này để lưu trữ phân tán.
  * **Replication factor:** Hệ số sao bản, tức số lượng bản sao của mỗi block được lưu trên các DataNode khác nhau trong cụm (ở đây đặt bằng 1).
  * **Tính chịu lỗi:** Hệ thống này chỉ có 1 DataNode duy nhất với replication factor = 1. Nếu DataNode này gặp sự cố hoặc ổ cứng hỏng, toàn bộ dữ liệu sẽ không thể truy cập được và không có bất kỳ bản sao nào trên node khác để phục hồi. Do đó, mô hình này không có tính chịu lỗi (Fault Tolerance).

### Q2: Why use userId as the Kafka key? What ordering guarantee does Kafka provide, and what guarantee does it not provide across three partitions?
* **Trả lời:**
  * **Lý do dùng userId làm key:** Kafka sử dụng thuật toán băm key (hash partitioning) để phân phối thông điệp vào các partition. Khi dùng `userId` làm key, tất cả các đánh giá của cùng một user sẽ luôn được chuyển vào **cùng một partition**.
  * **Cam kết thứ tự của Kafka:** Kafka đảm bảo thứ tự tuyệt đối (Strict FIFO Ordering) cho các thông điệp **bên trong cùng một partition**. Consumer đọc từ partition đó sẽ nhận được các event của user đúng theo thứ tự thời gian chúng được gửi.
  * **Điều không đảm bảo:** Kafka **KHÔNG** đảm bảo thứ tự toàn cục giữa các partition khác nhau. Khi một consumer đọc dữ liệu từ cả 3 partitions, thứ tự giữa các sự kiện của các user khác nhau sẽ bị đan xen ngẫu nhiên.

### Q3: Compare the logical input record counts and the query results from CSV and Parquet. Why must these match?
* **Trả lời:**
  * **So sánh:** Số lượng bản ghi đầu vào (input record counts = 100,836) và kết quả của phép đếm tổng hợp theo `movieId` từ hai nguồn CSV và Parquet là hoàn toàn giống nhau.
  * **Lý do phải khớp:** Parquet chỉ là một định dạng lưu trữ dạng cột (columnar storage format) có nén, được chuyển đổi nguyên vẹn từ dữ liệu CSV ban đầu. Quá trình chuyển đổi chỉ thay đổi cách tổ chức vật lý trên đĩa nhằm tối ưu đọc ghi, hoàn toàn không làm mất mát hay biến đổi dữ liệu logic. Việc đối chiếu này là bước kiểm tra tính toàn vẹn dữ liệu (data integrity check) bắt buộc của pipeline.

### Q4: Explain your measured runtime results. Do not claim that Parquet is always faster: consider schema inference, caching, Spark startup and this small dataset.
* **Trả lời:**
  * **Giải thích:** Trên tập dữ liệu nhỏ như MovieLens Small (~2.4 MB), thời gian thực thi giữa CSV và Parquet có thể không chênh lệch nhiều, thậm chí CSV đôi khi có kết quả tương đương hoặc nhanh hơn.
  * **Nguyên nhân:**
    1. *Khởi tạo Spark/JVM & Caching:* Thời gian khởi động context, phân bổ tài nguyên và cơ chế file cache của hệ điều hành chiếm tỷ trọng lớn hơn nhiều so với thời gian quét I/O thực tế.
    2. *Chi phí đọc Metadata:* Parquet lưu metadata phức tạp (footer, dictionary, stats); với file quá nhỏ, việc parse metadata này tạo ra overhead đáng kể.
    3. *Kích thước dữ liệu:* Lợi thế đọc theo cột (column pruning) của Parquet chỉ thể hiện rõ ràng khi dữ liệu lớn (hàng triệu/tỷ dòng, nhiều cột và vượt quá dung lượng RAM).

### Q5: What changes in the execution plan and totalDocsExamined? Explain why a selective lookup benefits from an index even if elapsed time changes very little.
* **Trả lời:**
  * **Thay đổi:** Trước khi đánh index, execution plan ở giai đoạn `COLLSCAN` (Collection Scan) và `totalDocsExamined` phải duyệt qua toàn bộ số lượng document trong collection (độ phức tạp $O(N)$). Sau khi tạo index trên `movie_id`, plan chuyển thành `IXSCAN` (Index Scan) và `totalDocsExamined` giảm xuống chỉ còn đúng `1` (độ phức tạp $O(\log N)$).
  * **Lợi ích dù thời gian ít thay đổi:** Với tập dữ liệu nhỏ (~ vài nghìn dòng), CPU xử lý trong RAM chỉ mất vài mili-giây nên thời gian chênh lệch không đáng kể. Tuy nhiên, khi dữ liệu tăng lên hàng chục triệu bản ghi, `COLLSCAN` sẽ làm nghẽn CPU và I/O gây sập database, trong khi `IXSCAN` chỉ cần vài phép so sánh trên cây B-Tree để tìm trực tiếp bản ghi với chi phí tài nguyên cực thấp.

### Q6: Does Presto copy the entire MongoDB collection into its own permanent storage? Describe the roles of Presto (query engine), MongoDB (data source) and the connector.
* **Trả lời:**
  * **Presto có copy dữ liệu không:** KHÔNG. Presto là một query engine phi trạng thái (stateless), không có hệ thống lưu trữ vĩnh viễn (persistent storage) riêng cho dữ liệu bảng.
  * **Vai trò các thành phần:**
    * *Presto (Query Engine):* Nhận câu truy vấn SQL từ người dùng, phân tích cú pháp (parse), tối ưu hóa kế hoạch thực thi (query plan), phân tán công việc và tổng hợp kết quả hoàn toàn trên RAM.
    * *MongoDB (Data Source):* Nơi lưu trữ vật lý bền vững của dữ liệu, có khả năng lọc (predicate pushdown) một phần điều kiện tại chỗ.
    * *MongoDB Connector:* Cầu nối trung gian giữa Presto và MongoDB, chịu trách nhiệm đọc schema của collection, biên dịch các toán tử truy vấn của Presto thành MongoDB query và stream dữ liệu theo dạng batch vào bộ nhớ của Presto.

### Q7: Suppose you rerun the JSON import without clearing the MongoDB collection or using idempotent upserts. What can go wrong? Propose a practical way to make the import repeatable.
* **Trả lời:**
  * **Rủi ro:** Nếu file JSON không có trường `_id` cố định, MongoDB sẽ tự sinh `_id` mới (ObjectId), dẫn đến việc dữ liệu bị nhân đôi (duplicate records). Điều này làm sai lệch toàn bộ số liệu thống kê trong các câu truy vấn sau này. Nếu file JSON có trường `_id` trùng lặp, lệnh import sẽ bắn lỗi `DuplicateKeyException` và ngừng giữa chừng.
  * **Giải pháp thực tế (Idempotent Import):**
    1. *Cách 1:* Sử dụng cờ `--drop` trong lệnh `mongoimport` (`mongoimport --drop ...`) để tự động xóa collection cũ trước khi nạp dữ liệu mới.
    2. *Cách 2:* Sử dụng cờ `--mode=upsert` cùng `--upsertFields=movie_id` để cập nhật lại các bản ghi đã tồn tại thay vì chèn mới, đảm bảo chạy lại bao nhiêu lần cũng cho ra kết quả duy nhất và chính xác.

### Q8: Compare the five technologies by their roles in this homework. Which components provide durable storage, message transport, computation and interactive querying? Identify one important limitation of this simplified single-machine deployment.
* **Trả lời:**
  * **Phân loại vai trò:**
    * *Durable Storage (Lưu trữ bền vững):* **HDFS** (lưu trữ file thô phân tán) và **MongoDB** (lưu trữ document NoSQL có cấu trúc phục vụ truy vấn).
    * *Message Transport (Truyền tải thông điệp/sự kiện):* **Kafka** (hệ thống hàng đợi phân tán publish-subscribe theo luồng).
    * *Computation (Tính toán & chuyển đổi theo lô):* **Apache Spark** (xử lý dữ liệu song song tốc độ cao trên bộ nhớ).
    * *Interactive Querying (Truy vấn tương tác):* **PrestoDB** (truy vấn SQL chuẩn trên nhiều nguồn dữ liệu NoSQL/Data Lake).
  * **Hạn chế lớn nhất của mô hình Single-Machine:** Mô hình máy đơn tạo ra điểm lỗi đơn lẻ (**Single Point of Failure - SPOF**); toàn bộ hệ thống mất đi khả năng chịu lỗi (fault tolerance) và tính sẵn sàng cao (high availability). Ngoài ra, các dịch vụ phải cạnh tranh tài nguyên (RAM, CPU, Disk I/O) trên cùng một máy chủ, không thể hiện được khả năng mở rộng ngang (horizontal scalability) thực sự của hệ thống phân tán.

---

## 5. Reproducibility Note (Hướng dẫn Tái hiện Thực nghiệm)
*(Đoạn văn 100–150 từ hướng dẫn tái hiện lại môi trường từ đầu)*

Để tái lập toàn bộ kết quả thực nghiệm trong báo cáo, trước tiên khởi động các container Docker bằng lệnh `docker compose up -d`. Xóa dữ liệu cũ trên HDFS bằng lệnh `hdfs dfs -rm -r -f /user/bdsp/hw3` và tạo lại thư mục `/user/bdsp/hw3/raw`. Upload lại hai file `ratings.csv` và `movies.csv`. Đối với Kafka, thực hiện xóa và tạo mới hai topics `ratings-5k` và `ratings-30k` bằng `kafka-topics.sh --delete` rồi `--create` để đưa offset về 0 trước khi chạy lại `kafka_producer.py`. Đối với MongoDB, sử dụng lệnh `mongoimport --drop` để làm sạch collection `movie_stats` trước khi import. Cuối cùng, thực thi script PySpark và truy vấn kiểm tra trên Presto CLI. Toàn bộ quy trình này đảm bảo môi trường đo đạc độc lập, không bị ảnh hưởng bởi dữ liệu rác hay caching từ các lần chạy trước.
