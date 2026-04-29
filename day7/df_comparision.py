import pandas as pd
 

df_src = pd.read_csv("employees_src_Org.csv")
df_tgt = pd.read_csv("employees_trg_Org.csv")
#print(df_tgt)
merged_df = pd.merge(df_src,df_tgt, how="outer",on="Id",indicator=True)
#merged_df_tgt = pd.merge(df_src,df_tgt, how="right",on="Id",indicator=True)
#print(merged_df_src)
#print(merged_df_src.columns)
#print (merged_df_src[merged_df_src["_merge"]=='left_only'])
#print (merged_df_tgt[merged_df_tgt["_merge"]=='right_only'])
macthed_df = (merged_df[merged_df["_merge"]=='both'])
#print(macthed_df)
#merged_df_tgt.to_csv("output.csv", index=False)

#print(df_src.columns)
columns = df_src.columns.tolist()
columns.remove("Id")
#print(columns)

 

 
compared = macthed_df[[f"{col}_x" for col in columns]].values != macthed_df[[f"{col}_y" for col in columns]].values


print(compared)
mismatch = macthed_df[compared.any(axis=1)]
print(mismatch)

result = []

for col in columns:
    temp = macthed_df[
        macthed_df[f"{col}_x"].fillna("NULL") != 
        macthed_df[f"{col}_y"].fillna("NULL")
    ][["Id", f"{col}_x", f"{col}_y"]].copy()
    
    # Rename columns
    temp.columns = ["Id", f"{col}_source", f"{col}_target"]
    
    if not temp.empty:
        result.append(temp)

# Combine all mismatches
final_output = pd.concat(result, ignore_index=True)

print(final_output)

