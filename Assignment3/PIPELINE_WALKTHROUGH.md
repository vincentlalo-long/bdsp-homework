#  PIPELINE 
## IT4931: BigData Storage and Processing — Assignment 3

---

## TABLE OF CONTENTS
1. [Phase 0: Environment Configuration & Dataset Verification](#phase-0-environment-configuration--dataset-verification)
2. [Part 1: HDFS — Cluster Initialization & Raw Storage](#part-1-hdfs--cluster-initialization--raw-storage)
3. [Part 2: Kafka — Replay Ratings Feed & Producer Throughput (E1)](#part-2-kafka--replay-ratings-feed--producer-throughput-e1)
4. [Part 3: Spark — Transformations & Format Benchmark: CSV vs Parquet (E2)](#part-3-spark--transformations--format-benchmark-csv-vs-parquet-e2)
5. [Part 4: MongoDB — Document Storage & B-Tree Indexing (E3)](#part-4-mongodb--document-storage--b-tree-indexing-e3)
6. [Part 5: Presto — Interactive SQL Queries over NoSQL](#part-5-presto--interactive-sql-queries-over-nosql)
7. [Environment Reset & Clean Up](#environment-reset--clean-up)

---

## Phase 0: Environment Configuration & Dataset Verification

### 0.1 Host Network Configuration (`/etc/hosts`)
Allow local PySpark and host processes to resolve NameNode and DataNode hostnames seamlessly:
```bash
sudo bash -c 'echo "127.0.0.1 datanode namenode" >> /etc/hosts'
```

### 0.2 Initial MovieLens Dataset Verification (`ratings.csv` & `movies.csv`)
Verify record counts (excluding the header line) and inspect sample headers:
```bash
echo "Ratings record count : $(tail -n +2 ratings.csv | wc -l)"
echo "Movies record count  : $(tail -n +2 movies.csv | wc -l)"
head -n 5 ratings.csv
head -n 5 movies.csv
```
*Expected deterministic counts:*
* `ratings.csv`: Exactly **100,836** data records (columns: `userId,movieId,rating,timestamp`).
* `movies.csv`: Exactly **9,742** data records (columns: `movieId,title,genres`).

---

## Part 1: HDFS — Cluster Initialization & Raw Storage

### Step 1.0: Start HDFS Cluster (NameNode & DataNode)
```bash
docker compose up -d namenode datanode
docker ps
```
*Wait 5–10 seconds for the NameNode and DataNode handshake to complete.*

---

### Step 1.1: Create Directory and Upload Raw Files to HDFS

* **Option 1 (Host one-liner via Docker):**
  ```bash
  docker exec namenode hdfs dfs -mkdir -p /user/bdsp/hw3/raw
  docker exec namenode hdfs dfs -put /data/ratings.csv /data/movies.csv /user/bdsp/hw3/raw/
  docker exec namenode hdfs dfs -chmod -R 777 /user/bdsp
  docker exec namenode hdfs dfs -ls -h /user/bdsp/hw3/raw
  docker exec namenode hdfs dfs -du -h /user/bdsp/hw3/raw
  ```

* **Option 2 (Interactive NameNode container shell):**
  ```bash
  # 1. Attach to NameNode shell
  docker exec -it namenode bash

  # 2. Execute HDFS commands inside container:
  hdfs dfs -mkdir -p /user/bdsp/hw3/raw
  hdfs dfs -put /data/ratings.csv /data/movies.csv /user/bdsp/hw3/raw/
  hdfs dfs -chmod -R 777 /user/bdsp
  hdfs dfs -ls -h /user/bdsp/hw3/raw
  hdfs dfs -du -h /user/bdsp/hw3/raw

  # 3. Exit container
  exit
  ```

*Expected outputs:*
* `ratings.csv`: **2.4 M** (2,483,723 bytes).
* `movies.csv`: **482.8 K** (494,431 bytes).

---

### Step 1.2: Check File Health and Block Distribution (`fsck`)

* **Option 1 (Host one-liner via Docker):**
  ```bash
  docker exec namenode hdfs fsck /user/bdsp/hw3/raw/ratings.csv -files -blocks -locations
  ```

* **Option 2 (Inside NameNode container):**
  ```bash
  hdfs fsck /user/bdsp/hw3/raw/ratings.csv -files -blocks -locations
  ```

*Expected deterministic metrics:*
* Status: **HEALTHY**.
* Number of blocks: Exactly **1 block** (length 2,483,723 bytes < default 128 MB block size).
* Replication Factor: `1` on the local DataNode.

---

## Part 2: Kafka — Replay Ratings Feed & Producer Throughput (E1)

### Step 2.0: Start Kafka Broker
```bash
docker compose up -d kafka
```
---

### Step 2.1: Create and Describe 2 Kafka Topics (3 Partitions, RF=1)

* **Option 1 (Host one-liner via Docker):**
  ```bash
  docker exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --topic ratings-5k --partitions 3 --replication-factor 1 --if-not-exists
  docker exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --topic ratings-30k --partitions 3 --replication-factor 1 --if-not-exists
  docker exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --describe --topic ratings-5k
  docker exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --describe --topic ratings-30k
  ```

* **Option 2 (Interactive Kafka container shell):**
  ```bash
  # 1. Attach to Kafka shell
  docker exec -it kafka bash

  # 2. Execute topic management commands:
  /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --topic ratings-5k --partitions 3 --replication-factor 1 --if-not-exists
  /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --topic ratings-30k --partitions 3 --replication-factor 1 --if-not-exists
  /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --describe --topic ratings-5k
  /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --describe --topic ratings-30k

  # 3. Exit container
  exit
  ```

---

### Step 2.2: Replay Feed and Measure Throughput for N = 5,000 Events
Run producer script from the host terminal:
```bash
python3 kafka_producer.py --topic ratings-5k --n 5000
```
*Expected output: Reports actual record count (5,000), elapsed seconds, and throughput (records/s).*

---

### Step 2.3: Replay Feed and Measure Throughput for N = 30,000 Events
```bash
python3 kafka_producer.py --topic ratings-30k --n 30000
```
*Expected output: Reports actual record count (30,000), elapsed seconds, and throughput (records/s).*

---

### Step 2.4: Verify Record Distribution Across Partitions

* **Option 1 (Host one-liner via Docker):**
  ```bash
  docker exec kafka /opt/kafka/bin/kafka-get-offsets.sh --bootstrap-server localhost:9092 --topic ratings-5k
  docker exec kafka /opt/kafka/bin/kafka-get-offsets.sh --bootstrap-server localhost:9092 --topic ratings-30k
  ```

* **Option 2 (Inside Kafka container shell):**
  ```bash
  /opt/kafka/bin/kafka-get-offsets.sh --bootstrap-server localhost:9092 --topic ratings-5k
  /opt/kafka/bin/kafka-get-offsets.sh --bootstrap-server localhost:9092 --topic ratings-30k
  ```

*Expected output: Sum of offsets across the 3 partitions matches total sent messages (5,000 for `ratings-5k`, 30,000 for `ratings-30k`).*

---

## Part 3: Spark — Transformations & Format Benchmark: CSV vs Parquet (E2)

*(Executed on Host / WSL2 Terminal — Requires NameNode & DataNode running)*

### Step 3.1: Load CSV from HDFS, Print Schemas and Record Counts
```bash
python3 part3_1_load.py
```
*Expected deterministic output:*
* `ratings` schema: `userId (int)`, `movieId (int)`, `rating (double)`, `timestamp (int)` — **100,836** rows.
* `movies` schema: `movieId (int)`, `title (string)`, `genres (string)` — **9,742** rows.

---

### Step 3.2: Compute Movie Summary (Filter >= 20, Top 10)
```bash
python3 part3_2_transform.py
```
*Expected deterministic output:*
* Movies with `rating_count >= 20`: Exactly **1,297** qualifying movies.
* Top 1 by rating count: *Forrest Gump (1994)* — 329 ratings, average rating 4.1641.

---

### Step 3.3: Export Curated Datasets to HDFS (Parquet & JSON Lines)
```bash
python3 part3_3_export.py
```
Inspect generated directories on HDFS:
```bash
docker exec namenode hdfs dfs -ls -h /user/bdsp/hw3/curated/
```
*Derived datasets exported to HDFS:*
1. `/user/bdsp/hw3/curated/ratings_parquet` (Raw typed ratings in Snappy Parquet format).
2. `/user/bdsp/hw3/curated/movie_stats_parquet` (Curated 1,297 movies summary in Parquet format).
3. `/user/bdsp/hw3/curated/movie_stats_json` (Curated summary in single JSON Lines file via `coalesce(1)`).

---

### Step 3.4: Format Benchmark: CSV vs Parquet (Experiment E2)
```bash
python3 part3_4_benchmark.py
```
*Expected output:*
* Executes 1 warm-up run + 3 timed runs per format.
* Parquet demonstrates faster execution time than CSV due to columnar projection and binary compression.
* Data integrity verification: `Matching: True` (identical 9,724 aggregate rows).

---

## Part 4: MongoDB — Document Storage & B-Tree Indexing (E3)

### Step 4.0: Start MongoDB Container
```bash
docker compose up -d mongodb
```

---

### Step 4.1: Retrieve JSON Lines from HDFS to Local Directory
```bash
mkdir -p movie_stats_json
docker exec namenode hdfs dfs -D dfs.client.use.datanode.hostname=false -get -f /user/bdsp/hw3/curated/movie_stats_json /data/movie_stats_json_tmp
cp movie_stats_json_tmp/part-*.json movie_stats_json/
rm -rf movie_stats_json_tmp
ls -lh movie_stats_json/
```

---

### Step 4.2: Import JSON Lines into MongoDB via `mongoimport`

* **Option 1 (Host one-liner via Docker pipe):**
  ```bash
  docker exec -i mongodb mongoimport --db bdsp_hw3 --collection movie_stats --type json --drop < $(ls movie_stats_json/part-*.json | head -n 1)
  ```

* **Option 2 (Inside MongoDB container):**
  ```bash
  docker exec -it mongodb bash
  mongoimport --db bdsp_hw3 --collection movie_stats --type json --file $(ls /data/movie_stats_json/part-*.json | head -n 1) --drop
  exit
  ```
*Expected output: `1297 document(s) imported successfully. 0 document(s) failed to import.`*

---

### Step 4.3: Verify Document Count and Data Types

* **Option 1 (Host one-liner via Docker `--eval`):**
  ```bash
  docker exec mongodb mongosh bdsp_hw3 --eval "
  print('Document Count:', db.movie_stats.countDocuments());
  print('Sample Document (movie_id = 1):');
  printjson(db.movie_stats.findOne({ movie_id: 1 }));
  "
  ```

* **Option 2 (Interactive `mongosh` CLI):**
  ```bash
  docker exec -it mongodb mongosh bdsp_hw3
  ```
  *Inside `bdsp_hw3>` prompt, run:*
  ```javascript
  db.movie_stats.countDocuments()
  db.movie_stats.findOne({ movie_id: 1 })
  ```
*Expected output: 1,297 documents. Fields `movie_id`, `rating_count`, and `avg_rating` are stored as numbers.*

---

### Step 4.4: Execution Plan BEFORE Index (COLLSCAN)

* **Option 1 (Host one-liner via Docker `--eval`):**
  ```bash
  docker exec mongodb mongosh bdsp_hw3 --eval 'printjson(db.movie_stats.find({ movie_id: 1 }).explain("executionStats"))'
  ```

* **Option 2 (Inside interactive `mongosh` CLI):**
  ```javascript
  db.movie_stats.find({ movie_id: 1 }).explain("executionStats")
  ```

*Expected output:*
* Winning stage: **`COLLSCAN`** (Collection Scan).
* `nReturned`: 1
* `totalDocsExamined`: **1297** (full collection scan).

---

### Step 4.5: Create B-Tree Index on `movie_id`

* **Option 1 (Host one-liner via Docker `--eval`):**
  ```bash
  docker exec mongodb mongosh bdsp_hw3 --eval 'db.movie_stats.createIndex({ movie_id: 1 })'
  ```

* **Option 2 (Inside interactive `mongosh` CLI):**
  ```javascript
  db.movie_stats.createIndex({ movie_id: 1 })
  ```
*Expected output: Returns index name `movie_id_1`.*

---

### Step 4.6: Execution Plan AFTER Index (IXSCAN)

* **Option 1 (Host one-liner via Docker `--eval`):**
  ```bash
  docker exec mongodb mongosh bdsp_hw3 --eval 'printjson(db.movie_stats.find({ movie_id: 1 }).explain("executionStats"))'
  ```

* **Option 2 (Inside interactive `mongosh` CLI):**
  ```javascript
  db.movie_stats.find({ movie_id: 1 }).explain("executionStats")
  exit
  ```

*Expected output:*
* Winning stage: **`FETCH`** -> input stage: **`IXSCAN`** (Index Scan on `movie_id_1`).
* `nReturned`: 1
* `totalDocsExamined`: **1** (reduced from 1,297 to exactly 1).

---

## Part 5: Presto — Interactive SQL Queries over NoSQL

### Step 5.1: Start PrestoDB Container
```bash
docker compose up -d presto
docker logs presto --tail 10
```

---

### Step 5.2: Explore Schemas, Tables and Table Structure

* **Option 1 (Host one-liner via `--execute`):**
  ```bash
  docker exec presto presto-cli --server localhost:8080 --catalog mongodb --schema bdsp_hw3 --execute "SHOW SCHEMAS; SHOW TABLES; DESCRIBE movie_stats;"
  ```

* **Option 2 (Interactive `presto-cli` session):**
  ```bash
  docker exec -it presto presto-cli --server localhost:8080 --catalog mongodb --schema bdsp_hw3
  ```
  *Inside `presto:bdsp_hw3>` prompt, run:*
  ```sql
  SHOW SCHEMAS;
  SHOW TABLES;
  DESCRIBE movie_stats;
  ```
*Expected output: Table `movie_stats` discovered with columns `movie_id (bigint)`, `title (varchar)`, `rating_count (bigint)`, `avg_rating (double)`.*

---

### Step 5.3: Query Top 10 Movies by Average Rating (rating_count >= 20)

* **Option 1 (Host one-liner via `--execute`):**
  ```bash
  docker exec presto presto-cli --server localhost:8080 --catalog mongodb --schema bdsp_hw3 --execute "
  SELECT movie_id, title, rating_count, avg_rating
  FROM movie_stats
  WHERE rating_count >= 20
  ORDER BY avg_rating DESC, rating_count DESC, movie_id ASC
  LIMIT 10;
  "
  ```

* **Option 2 (Inside interactive `presto-cli` session):**
  ```sql
  SELECT movie_id, title, rating_count, avg_rating
  FROM movie_stats
  WHERE rating_count >= 20
  ORDER BY avg_rating DESC, rating_count DESC, movie_id ASC
  LIMIT 10;

  quit;
  ```

*Expected deterministic Top 3 movies:*
1. `1104` | *Streetcar Named Desire, A (1951)* | 20 ratings | avg: 4.475
2. `318`  | *Shawshank Redemption, The (1994)* | 317 ratings | avg: 4.429
3. `922`  | *Sunset Blvd. (1950)* | 27 ratings | avg: 4.3333

---

### Step 5.4: Cross-Check Top 3 Movies Against MongoDB

* **Option 1 (Host one-liner via Docker `--eval`):**
  ```bash
  docker exec mongodb mongosh bdsp_hw3 --eval "
  print('--- Top 1: movie_id = 1104 ---');
  printjson(db.movie_stats.findOne({ movie_id: 1104 }, { _id: 0 }));
  print('--- Top 2: movie_id = 318 ---');
  printjson(db.movie_stats.findOne({ movie_id: 318 }, { _id: 0 }));
  print('--- Top 3: movie_id = 922 ---');
  printjson(db.movie_stats.findOne({ movie_id: 922 }, { _id: 0 }));
  "
  ```

* **Option 2 (Inside interactive `mongosh bdsp_hw3`):**
  ```javascript
  db.movie_stats.findOne({ movie_id: 1104 }, { _id: 0 })
  db.movie_stats.findOne({ movie_id: 318 }, { _id: 0 })
  db.movie_stats.findOne({ movie_id: 922 }, { _id: 0 })
  ```
*Expected output: All fields (`title`, `rating_count`, `avg_rating`) match Presto SQL output 100%.*

---

## Environment Reset & Clean Up

To reset the environment to a clean state:
```bash
# 1. Clean HDFS user directory
docker exec namenode hdfs dfs -rm -r -f /user/bdsp/hw3

# 2. Delete Kafka topics (resets offsets to 0)
docker exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --delete --topic ratings-5k --if-exists
docker exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --delete --topic ratings-30k --if-exists

# 3. Drop MongoDB collection
docker exec mongodb mongosh bdsp_hw3 --eval "db.movie_stats.drop();"

# 4. Remove local JSON directory
rm -rf movie_stats_json/
```

---
*Document verified and updated on 09/11/2026.*
