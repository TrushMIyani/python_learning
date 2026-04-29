import sqlite3
import pandas as pd
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Album ", conn)
df_target = pd.read_sql("SELECT * FROM Album_target ", conn)