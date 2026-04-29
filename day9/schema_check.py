import sqlite3
import pandas as pd
from pathlib import Path

db_path = Path(__file__).resolve().parent / "Chinook_Sqlite.sqlite"

conn = sqlite3.connect(db_path)

df_source = pd.read_sql("SELECT * FROM Album ", conn)
df_target = pd.read_sql("SELECT ArtistId FROM Album_target ", conn)


src_cols = set(df_source.columns)
tgt_cols= set(df_target.columns)
src_dtype = df_source.dtypes.to_dict()
trg_dtype = df_target.dtypes.to_dict()


common_col = src_cols & tgt_cols
print (common_col)


not_matched_dtype = {}

for col in common_col:
    try:
        if src_dtype[col] != trg_dtype[col]:
            not_matched_dtype[f"{col}_not_matches"]= {
                "source": src_dtype[col],
                 "target": trg_dtype[col]
                }
    except Exception as e:
        r= {
            "status":"Error",
            "message":str(e)
        }


print(not_matched_dtype)

result= {}
if src_cols==tgt_cols:
    result={

        "status":"Pass"
    }
else:
    result={
        "status":"Fail",
        "missing cols from source": list(tgt_cols-src_cols),
        "missing cols from target": list(src_cols-tgt_cols),
        "datatype mismatch": not_matched_dtype
    }

print(result)