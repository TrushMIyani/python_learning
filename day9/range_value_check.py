import pandas as pd
import sqlite3 
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Customer ", conn)

# checks CustomerId column one by one and returns true if matches else returns false
df_filtered1 = df_source["CustomerId"].isin([1,2])
#print(df_filtered1)

# print entier row where value is in range
df_filtered2 = df_source[df_filtered1]
#print(df_filtered2)


#checks multiple column for range, returns true only if both column is satisfied conditions
df_filtered3 = df_source["CustomerId"].isin([1,2]) & df_source["FirstName"].isin(["Leonie"])
#print(df_filtered3)
df_filtered4= df_source[df_filtered3]
#print(df_filtered4)


# below is the dictionary meethod, checks given condition for entier row. whatever matches gives true others are returned as false.
df_filtered5= df_source.isin({
    "CustomerId": [1,2],
    "FirstName": ["Leonie"]})

#print(df_filtered5)

#checking the range with combination of columns, like tuple. gives true only if both column satisfied together. similar to above one
df_filtered6=df_source[["CustomerId","FirstName"]].apply(tuple,axis=1).isin([
(1,"xyz"),
(2,"Leonie")

])
print(df_filtered6)




