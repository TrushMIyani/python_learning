import sqlite3
import pandas as pd
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Album ", conn)
df_target = pd.read_sql("SELECT * FROM Album_target ", conn)
src_count = len(df_source)
trg_count = len(df_target)

result ={}
if src_count==trg_count:

    result ={
        "status": "Pass"
    }
else:
    result={
        "status":"Fail"
    }
print(result)

conn.close()
