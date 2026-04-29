import pandas as pd 

src = pd.read_csv("employees_src_Org.csv")
tgt = pd.read_csv("employees_trg_Org.csv")

merge_df = pd.merge(src,tgt,on="Id",how="outer",indicator=True,suffixes=("_source", "_target"))

print(merge_df)

missing_from_source = merge_df[ merge_df["_merge"] == "right_only"]
print(missing_from_source["Id"])

src_col = set(src.columns)
tgt_col = set(tgt.columns)
key="Id"
src_col = set(src.columns)
missing_col_src =  src_col-tgt_col
print(missing_col_src)

col_to_compare = src.columns.drop(key)

print(col_to_compare)

mismatch_frames = []

for col in col_to_compare:
    src_col_m = f"{col}_source"
    tgt_col_m = f"{col}_target"
    src_vals = merge_df[src_col_m]
    tgt_vals = merge_df[tgt_col_m]

    mask = (
        (src_vals.isna() & tgt_vals.notna())
        | (src_vals.notna() & tgt_vals.isna())
        | (src_vals.notna() & tgt_vals.notna() & src_vals.ne(tgt_vals))
    )

    temp =  merge_df.loc[mask,[key,src_col_m,tgt_col_m]].copy()
    temp["mismatched"] = col
    temp = temp.rename(columns={src_col_m: "source_value", tgt_col_m: "target_value"})

    if not temp.empty:
        mismatch_frames.append(temp)

# check to know what happens if we dont use concat below
print(mismatch_frames)

if mismatch_frames:
    result = pd.concat(mismatch_frames, ignore_index=True)
else:
    result = pd.DataFrame(columns=[key, "source_value", "target_value", "mismatched"])

#print(result)
