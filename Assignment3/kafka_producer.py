import sys
import csv
import json
import time
import argparse
from kafka import KafkaProducer

def run_producer(topic: str, n: int, ratings_path: str = "ratings.csv", bootstrap_servers: str = "localhost:9092"):
    print(f"\n==========================================")
    print(f"Starting Kafka Producer: Topic='{topic}', N={n}")
    print(f"Bootstrap Server: {bootstrap_servers}")
    print(f"Source file: {ratings_path}")
    print(f"==========================================")

    # Initialize KafkaProducer with acknowledgements
    producer = KafkaProducer(
        bootstrap_servers=bootstrap_servers,
        acks=1, # Use acknowledgements as required by the assignment
        retries=3
    )

    # Read ratings.csv using csv.DictReader
    records = []
    with open(ratings_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader):
            if idx >= n:
                break
            records.append(row)

    actual_n = len(records)
    print(f"Read {actual_n} rows from {ratings_path}. Publishing...")

    # Start timer as specified in assignment logic
    start = time.perf_counter()
    for row in records:
        producer.send(
            topic,
            key=str(row["userId"]).encode("utf-8"),
            value=json.dumps(row).encode("utf-8")
        )

    # Flush all messages before stopping the timer
    producer.flush()
    elapsed = time.perf_counter() - start
    throughput = actual_n / elapsed

    print(f"--- RESULTS FOR {topic} (N={actual_n}) ---")
    print(f"Actual record count : {actual_n}")
    print(f"Elapsed seconds     : {elapsed:.4f} s")
    print(f"Throughput          : {throughput:.2f} records/s (events/s)")
    print(f"==========================================\n")

    producer.close()
    return actual_n, elapsed, throughput

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Kafka Ratings Producer for HW3")
    parser.add_argument("--topic", type=str, required=True, help="Kafka topic name (e.g. ratings-5k, ratings-30k)")
    parser.add_argument("--n", type=int, required=True, help="Number of records to publish (e.g. 5000, 30000)")
    parser.add_argument("--csv", type=str, default="ratings.csv", help="Path to ratings.csv")
    parser.add_argument("--bootstrap", type=str, default="localhost:9092", help="Kafka bootstrap server")
    args = parser.parse_args()

    run_producer(args.topic, args.n, args.csv, args.bootstrap)
