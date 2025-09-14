# Data Engineering E-commerce Pipeline

## Deskripsi
Proyek ini membangun pipeline ETL end-to-end menggunakan dataset E-commerce dari Kaggle.  
Pipeline mencakup extract → transform → load serta simulasi streaming dengan Kafka.

## Struktur
- `etl/` : script ETL (extract, transform, load, orchestrator)
- `streaming/` : producer-consumer Kafka + Spark Streaming
- `sql/` : query analitik (revenue, top product, dll)
- `notebooks/eda.ipynb` : EDA dataset
- `config/db_config.json` : konfigurasi DB
- `raw_data/` : dataset mentah dari Kaggle
- `processed_data/` : hasil transformasi (parquet/csv)

## Cara Menjalankan
1. Install requirements  
   ```bash
   pip install -r requirements.txt
   ```

2. Jalankan pipeline ETL  
   ```bash
   python etl/pipeline.py
   ```

3. Jalankan query SQL di folder `sql/` untuk analisis.

4. (Opsional) Jalankan Kafka streaming dengan:  
   ```bash
   python streaming/producer.py
   python streaming/consumer.py
   ```

## Teknologi
- Python, PySpark
- PostgreSQL
- Apache Kafka
- Pandas, SQL

