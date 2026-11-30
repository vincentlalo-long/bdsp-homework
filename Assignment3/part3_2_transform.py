import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, avg, round

# Set HDFS user to root
os.environ["HADOOP_USER_NAME"] = "root"

def main():
    print("=" * 60)
    print("PART 3.2: COMPUTE MOVIE SUMMARY (FILTER >= 20, TOP 10)")
    print("=" * 60)

    # Initialize SparkSession in local mode
    spark = SparkSession.builder \
        .appName("HW3_Part3_2_Transform") \
        .master("local[*]") \
        .config("spark.hadoop.fs.defaultFS", "hdfs://localhost:9000") \
        .config("spark.hadoop.dfs.client.use.datanode.hostname", "true") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")

    # Load datasets from HDFS
    ratings = (spark.read.option("header", True).option("inferSchema", True)
               .csv("hdfs:///user/bdsp/hw3/raw/ratings.csv"))
    movies = (spark.read.option("header", True).option("inferSchema", True)
              .csv("hdfs:///user/bdsp/hw3/raw/movies.csv"))

    # 1. Group by movieId: count ratings and compute mean rating rounded to 4 decimals
    movie_agg = ratings.groupBy("movieId").agg(
        count("rating").alias("rating_count"),
        round(avg("rating"), 4).alias("avg_rating")
    )

    # 2. Join with movies to get titles, filter rating_count >= 20, alias columns
    movie_stats = (movie_agg
                   .join(movies, "movieId")
                   .filter(col("rating_count") >= 20)
                   .select(
                       col("movieId").alias("movie_id"),
                       col("title"),
                       col("rating_count"),
                       col("avg_rating")
                   ))

    total_qualifying = movie_stats.count()
    print(f"\nTotal qualifying movies with rating_count >= 20: {total_qualifying}")

    # 3. Show first ten rows sorted by rating_count descending
    print("\nFirst ten rows sorted by rating_count descending:")
    movie_stats.orderBy(col("rating_count").desc()).show(10, truncate=False)
    print("=" * 60)

    spark.stop()

if __name__ == "__main__":
    main()
