import sqlite3
import pandas as pd
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Album ", conn)
df_target = pd.read_sql("SELECT * FROM Album_target ", conn)

print(df_source["AlbumId"])
df_source_col_check =df_source[df_source["AlbumId"] <=18]
print(df_source_col_check)
result={}
if not df_source_col_check.empty:
    result = {
        "status":"fail",
        "count_failed": len(df_source_col_check),
        "data with incorrect value": df_source_col_check
    }
else:
    result={
        "status":"pass"
    }

print (result)
