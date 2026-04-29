import pandas as pd

df1 = pd.read_csv("employees_src_Org.csv")
#print (df1.describe())

#df2 = pd.read_csv("employees_trg_Org.csv")

filterd_df = df1[df1["First_Name"].isin(["Douglas","Thomas"])]
print(filterd_df)
sorted_df = df1.sort_values(by="Id", ascending=False)
print(sorted_df)