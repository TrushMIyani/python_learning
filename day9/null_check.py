import pandas as pd
import sqlite3 
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Album ", conn)
df_null = df_source[df_source["AlbumId"].isnull()]

#print (df_null)

# checks entier df for all the columns
#print( df_source.isnull())



# checks df for given column
#print( df_source["AlbumId"].isnull())

# checks df for entier table, returns single true/false per column(i.e series for entier table)
#print( df_source.isnull().any())

# checks df for given column, returns single false if any value in a column is null
#print( df_source["AlbumId"].isnull().any())

# checks df for given column, gives count of null value in col
#print( df_source["AlbumId"].isnull().sum())

# prints entier df where AlbumId is null
#print(df_source[df_source["AlbumId"].isnull()])

result= {}
if df_source["AlbumId"].isnull().any():
    df_null.to_csv("null_values.csv",index=False)
    result={
        "status": "Fail",
        "count of null for albumId": df_source["AlbumId"].isnull().sum(),

    }
else:
    result={
        "status":"Pass"
    }

#print(result)


