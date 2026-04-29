import pandas as pd
import sqlite3 
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Customer ", conn)
result = {}
df_source = pd.read_sql("SELECT * FROM Customer ", conn)
if df_source["CustomerId"].is_unique:
    result={
        "status":"column is unique"
    }
elif df_source["CustomerId"].duplicated().any():
    result={
         "status":"column is duplicated"
    }

print(result)