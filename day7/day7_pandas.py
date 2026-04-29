import pandas as pd
 

df_src = pd.read_csv("employees_src_Org.csv")
df_tgt = pd.read_csv("employees_trg_Org.csv")
#df_src.rename(columns={"Id":"emp_id"},inplace=True)
print(df_src.columns)
print(df_tgt.head())

merged_df = pd.merge(df_src, df_tgt, left_on='Id', right_on='Id', how='inner')

print(merged_df.head())
print(merged_df.columns)
print(df_src.equals(df_tgt))

print(df_src.merge(df_tgt, on="Id", how="inner"))