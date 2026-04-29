import pandas as pd
import sqlite3 
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Customer ", conn)

#adds total in one more column, similar to partiton by sum
df_source["city_total"] = df_source.groupby("City",as_index=False)["SupportRepId"].transform("sum")
#print (df_source)

# max value per group
df_source["city_max"] = df_source.groupby("City",as_index=False)["SupportRepId"].transform("max")
max_row = df_source[df_source["SupportRepId"]== df_source["city_max"]]
print(max_row)

