import sqlite3
import pandas as pd

def load_to_sqlite(df: pd.DataFrame, db_path: str = "sales.db"):
    conn = sqlite3.connect(db_path)
    df.to_sql("sales_clean", conn, if_exists="replace", index=False)
    conn.commit()
    conn.close()

def validate_load(db_path: str = "sales.db"):
    conn = sqlite3.connect(db_path)
    query = "SELECT customer, SUM(amount) AS total_spent FROM sales_clean GROUP BY customer"
    rows = conn.execute(query).fetchall()
    conn.close()
    return rows
