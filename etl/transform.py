from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as _sum, count

def transform_data(input_path, output_path):
    spark = SparkSession.builder.appName("ETL-Transform").getOrCreate()

    orders = spark.read.csv(f"{input_path}/olist_orders_dataset.csv", header=True, inferSchema=True)
    payments = spark.read.csv(f"{input_path}/olist_order_payments_dataset.csv", header=True, inferSchema=True)

    df = orders.join(payments, on="order_id", how="left")
    df = df.withColumn("total_payment", col("payment_value"))

    revenue_per_customer = df.groupBy("customer_id").agg(
        _sum("total_payment").alias("total_revenue"),
        count("order_id").alias("total_orders")
    )

    df.write.mode("overwrite").parquet(f"{output_path}/orders_with_payments")
    revenue_per_customer.write.mode("overwrite").parquet(f"{output_path}/revenue_per_customer")

    print("✅ Transform completed. Output saved to processed_data/")
    spark.stop()

if __name__ == "__main__":
    transform_data("../raw_data", "../processed_data")
