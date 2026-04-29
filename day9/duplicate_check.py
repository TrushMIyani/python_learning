import sqlite3
import pandas as pd
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Album union all SELECT * FROM Album_target", conn)

duplicate_df=df_source[df_source.duplicated()]
print(duplicate_df)

print(df_source.duplicated(subset=["AlbumId"],keep=False))

result= {}
if  duplicate_df.empty:
    result = {
        "status": "Pass"

    }
else:
    duplicate_df.to_csv("duplicated_records.csv",index=False)
    result = {
        "status":"fail",
        "duplicated records count": len(duplicate_df)
    }



df_results = pd.DataFrame.from_dict(result, orient="index")
df_results.reset_index(inplace=True)
df_results.rename(columns={"index": "validation"}, inplace=True)

df_results.to_csv("validation_report.csv", index=False)