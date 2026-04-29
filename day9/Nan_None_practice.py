import pandas as pd
import sqlite3 
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM test ", conn)

print(df_source)

print(type(df_source["Age"][0]))
print(type(df_source["Name"][1]))