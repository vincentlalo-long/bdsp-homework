import os
import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import count

# Set HDFS user to root
os.environ["HADOOP_USER_NAME"] = "root"

def main():
    print("=" * 60)
    print("PART 3.4: EXPERIMENT E2 - FORMAT BENCHMARK: CSV VS PARQUET")
    print("=" * 60)

    # Initialize SparkSession in local mode
    spark = SparkSession.builder \
        .appName("HW3_Part3_4_Benchmark") \
        .master("local[*]") \
        .config("spark.hadoop.fs.defaultFS", "hdfs://localhost:9000") \
        .config("spark.hadoop.dfs.client.use.datanode.hostname", "true") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")

    # Load from two different HDFS storage formats
    print("\nLoading datasets from HDFS...")
    df_csv = spark.read.option("header", True).option("inferSchema", True).csv("hdfs:///user/bdsp/hw3/raw/ratings.csv")
    df_parquet = spark.read.parquet("hdfs:///user/bdsp/hw3/curated/ratings_parquet")

    def run_aggregate_query(df):
        # Aggregate query: count ratings by movieId with materializing action collect()
        return df.groupBy("movieId").agg(count("rating").alias("cnt")).orderBy("movieId").collect()

    # --- 1. CSV BENCHMARK ---
    print("\n" + "-" * 50)
    print("1. MEASURING AGGREGATE RUNTIME ON CSV FORMAT")
    print("-" * 50)
    print("Warming up CSV path (1 run)...")
    run_aggregate_query(df_csv)

    csv_times = []
    for i in range(1, 4):
        t0 = time.perf_counter()
        res_csv = run_aggregate_query(df_csv)
        elapsed = time.perf_counter() - t0
        csv_times.append(elapsed)
        print(f"  -> CSV Run {i}     : {elapsed:.4f} s (returned {len(res_csv)} rows)")

    csv_median = sorted(csv_times)[1]
    print(f"  => CSV Median Runtime: {csv_median:.4f} s")

    # --- 2. PARQUET BENCHMARK ---
    print("\n" + "-" * 50)
    print("2. MEASURING AGGREGATE RUNTIME ON PARQUET FORMAT")
    print("-" * 50)
    print("Warming up Parquet path (1 run)...")
    run_aggregate_query(df_parquet)

    parquet_times = []
    for i in range(1, 4):
        t0 = time.perf_counter()
        res_parquet = run_aggregate_query(df_parquet)
        elapsed = time.perf_counter() - t0
        parquet_times.append(elapsed)
        print(f"  -> Parquet Run {i} : {elapsed:.4f} s (returned {len(res_parquet)} rows)")

    parquet_median = sorted(parquet_times)[1]
    print(f"  => Parquet Median Runtime: {parquet_median:.4f} s")

    # --- 3. VERIFY DATA INTEGRITY ---
    print("\n" + "-" * 50)
    print("3. OUTPUT VERIFICATION")
    print("-" * 50)
    matching = (res_csv == res_parquet)
    print(f"Logical input record counts: CSV = {df_csv.count()} | Parquet = {df_parquet.count()}")
    print(f"Aggregate result row counts: CSV = {len(res_csv)} | Parquet = {len(res_parquet)}")
    print(f"Query outputs match 100%   : {matching}")

    print("\n" + "=" * 60)
    print("SUMMARY EXPERIMENT TABLE (E2):")
    print(f"CSV Runs (s)     : {[f'{x:.4f}' for x in csv_times]} | Median: {csv_median:.4f} s")
    print(f"Parquet Runs (s) : {[f'{x:.4f}' for x in parquet_times]} | Median: {parquet_median:.4f} s")
    print(f"Matching Results : {matching}")
    print("=" * 60)

    spark.stop()

if __name__ == "__main__":
    main()
