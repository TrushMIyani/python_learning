import pandas as pd
import sqlite3 
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Customer ", conn)


# group by city, sum of col SupportRepId
sum_agg_df = df_source.groupby("City")["SupportRepId"].sum()
#print(sum_agg_df)

# finds the counts of rows per city - similar to count(*)
count_agg_df = df_source.groupby("City").size()
#print(count_agg_df)

# find the duplicate
dupli_count_agg_df = df_source.groupby("City").size().reset_index(name="count")
duplicated_records = dupli_count_agg_df[dupli_count_agg_df["count"]>1]
#print(duplicated_records)

# reset_index - this removes city as index and make it as a column value. By deault city becomes index in output
sum_agg_df_reset_index = df_source.groupby("City")["SupportRepId"].sum().reset_index()
#print(sum_agg_df_reset_index)

# applying multiple agg logic on a column
multi_agg_df = df_source.groupby("City")["SupportRepId"].agg(["sum","max","min"])
#print(multi_agg_df)

# applying multiple agg logic on multiple col
multi_col_agg_df = df_source.groupby(["City","CustomerId"])["SupportRepId"].agg(["sum","max","min"])
#print(multi_col_agg_df)

# as_index=False prevents from column (city) becoming an index
as_index_df=df_source.groupby("City",as_index=False)["SupportRepId"].sum()
print(as_index_df)
