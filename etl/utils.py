import psycopg2
import json

def get_db_connection():
    with open("../config/db_config.json") as f:
        cfg = json.load(f)
    conn = psycopg2.connect(**cfg)
    return conn
