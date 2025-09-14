from extract import extract_data
from transform import transform_data
from load import load_to_postgres

def run_pipeline():
    print("🚀 Starting ETL pipeline...")
    extract_data("../raw_data/olist_orders_dataset.csv")
    transform_data("../raw_data", "../processed_data")
    load_to_postgres("../processed_data/revenue_per_customer", "revenue_per_customer")
    print("✅ ETL pipeline completed.")

if __name__ == "__main__":
    run_pipeline()
