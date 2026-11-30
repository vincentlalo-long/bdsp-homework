import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, avg, round

# Set HDFS user to root
os.environ["HADOOP_USER_NAME"] = "root"

def main():
    print("=" * 60)
    print("PART 3.3: EXPORT PARQUET AND JSON LINES TO HDFS")
    print("=" * 60)

    # Initialize SparkSession in local mode
    spark = SparkSession.builder \
        .appName("HW3_Part3_3_Export") \
        .master("local[*]") \
        .config("spark.hadoop.fs.defaultFS", "hdfs://localhost:9000") \
        .config("spark.hadoop.dfs.client.use.datanode.hostname", "true") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")

    # Load datasets
    ratings = (spark.read.option("header", True).option("inferSchema", True)
               .csv("hdfs:///user/bdsp/hw3/raw/ratings.csv"))
    movies = (spark.read.option("header", True).option("inferSchema", True)
              .csv("hdfs:///user/bdsp/hw3/raw/movies.csv"))

    movie_stats = (ratings.groupBy("movieId").agg(
        count("rating").alias("rating_count"),
        round(avg("rating"), 4).alias("avg_rating")
    ).join(movies, "movieId")
     .filter(col("rating_count") >= 20)
     .select(
         col("movieId").alias("movie_id"),
         col("title"),
         col("rating_count"),
         col("avg_rating")
     ))

    # 1. Write raw typed ratings to Parquet
    print("\n[1] Writing raw typed ratings to Parquet...")
    ratings.write.mode("overwrite").parquet("hdfs:///user/bdsp/hw3/curated/ratings_parquet")
    print("    -> Successfully written: hdfs:///user/bdsp/hw3/curated/ratings_parquet")

    # 2. Write movie_stats to Parquet
    print("\n[2] Writing movie summary to Parquet...")
    movie_stats.write.mode("overwrite").parquet("hdfs:///user/bdsp/hw3/curated/movie_stats_parquet")
    print("    -> Successfully written: hdfs:///user/bdsp/hw3/curated/movie_stats_parquet")

    # 3. Write movie_stats to JSON Lines (coalesce(1))
    print("\n[3] Writing movie summary to JSON Lines...")
    movie_stats.coalesce(1).write.mode("overwrite").json("hdfs:///user/bdsp/hw3/curated/movie_stats_json")
    print("    -> Successfully written: hdfs:///user/bdsp/hw3/curated/movie_stats_json")

    print("\n" + "=" * 60)
    print("ALL DERIVED DATASETS SUCCESSFULLY EXPORTED TO HDFS!")
    print("=" * 60)

    spark.stop()

if __name__ == "__main__":
    main()
