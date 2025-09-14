import os
import pandas as pd
from sqlalchemy import create_engine

def load_to_postgres(input_path, table_name):
    engine = create_engine("postgresql+psycopg2://user:password@localhost:5432/ecommerce")
    
    if not os.path.exists(input_path):
        print(f"⚠️ Path {input_path} tidak ditemukan.")
        return

    df = pd.read_parquet(input_path)
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)
    print(f"✅ Loaded data to PostgreSQL table: {table_name}")

if __name__ == "__main__":
    load_to_postgres("../processed_data/revenue_per_customer", "revenue_per_customer")
