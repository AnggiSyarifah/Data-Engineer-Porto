import pandas as pd
import os

def extract_data(file_path: str):
    if not os.path.exists(file_path):
        print(f"⚠️ File {file_path} tidak ditemukan.")
        return None
    df = pd.read_csv(file_path)
    print(f"✅ Extracted {len(df)} rows from {file_path}")
    return df

if __name__ == "__main__":
    extract_data("../raw_data/olist_orders_dataset.csv")
