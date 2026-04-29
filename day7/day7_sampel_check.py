import pandas as pd

# 🔹 Sample Data
df1 = pd.read_csv("employees_src_Org.csv")

df2 = pd.read_csv("employees_trg_Org.csv")

# 🔹 Primary Key
key = "Id"

# 🔹 Merge DataFrames
merged = pd.merge(
    df1,
    df2,
    on=key,
    how="outer",
    suffixes=("_source", "_target"),
    indicator=True
)
print(merged)
# 🔹 Columns to compare (excluding key)
columns = [col for col in df1.columns if col != key]

# 🔹 Store mismatches
mismatch_list = []

for col in columns:
    src_col = f"{col}_source"
    tgt_col = f"{col}_target"

    # ✅ Handle NULLs properly (NaN == NaN should NOT be mismatch)
    mask = (merged[src_col] != merged[tgt_col]) & ~(
        merged[src_col].isna() & merged[tgt_col].isna()
    )

    # ✅ Get only mismatched rows
    temp = merged.loc[mask, [key, src_col, tgt_col]].copy()

    # Rename for clean output
    temp.rename(columns={
        src_col: "source_value",
        tgt_col: "target_value"
    }, inplace=True)

    temp["column_name"] = col

    mismatch_list.append(temp)

# 🔹 Combine all mismatches
print("***** m list",mismatch_list)
if mismatch_list:
    mismatch_df = pd.concat(mismatch_list, ignore_index=True)
else:
    mismatch_df = pd.DataFrame(columns=[key, "column_name", "source_value", "target_value"])

# 🎯 Get only 10 sample mismatches
sample_mismatch = mismatch_df.head(15)
# OR random:
# sample_mismatch = mismatch_df.sample(n=min(10, len(mismatch_df)), random_state=42)

# 🔹 Final Output
print("\n===== SAMPLE MISMATCH REPORT =====\n")
print(sample_mismatch)