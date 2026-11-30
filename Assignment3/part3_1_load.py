import os
from pyspark.sql import SparkSession

# Set HDFS user to root
os.environ["HADOOP_USER_NAME"] = "root"

def main():
    print("=" * 60)
    print("PART 3.1: LOAD CSV FROM HDFS AND INSPECT SCHEMA")
    print("=" * 60)

    # Initialize SparkSession in local mode
    spark = SparkSession.builder \
        .appName("HW3_Part3_1_Load") \
        .master("local[*]") \
        .config("spark.hadoop.fs.defaultFS", "hdfs://localhost:9000") \
        .config("spark.hadoop.dfs.client.use.datanode.hostname", "true") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")

    # Load ratings.csv and movies.csv from HDFS
    ratings = (spark.read.option("header", True).option("inferSchema", True)
               .csv("hdfs:///user/bdsp/hw3/raw/ratings.csv"))
    movies = (spark.read.option("header", True).option("inferSchema", True)
              .csv("hdfs:///user/bdsp/hw3/raw/movies.csv"))

    # Print schema and record counts
    print("\n[1] Ratings Schema:")
    ratings.printSchema()
    print(f"Total ratings record count: {ratings.count()}")

    print("\n[2] Movies Schema:")
    movies.printSchema()
    print(f"Total movies record count: {movies.count()}")
    print("=" * 60)

    spark.stop()

if __name__ == "__main__":
    main()
