import pandas as pd 

src = pd.read_csv("employees_src_Org.csv")
tgt = pd.read_csv("employees_trg_Org.csv")

# count check
if len(src)==len(tgt):
    result = {
        "Status of count check": "Pass"

    }
else:
    result= {
        "status": "Fail"
    }

print(result)

#schema check
src_columns = set(src.columns)
tgt_columns = set(tgt.columns)

missing_in_source = tgt_columns-src_columns
#print (missing_in_source)

if src_columns==tgt_columns:
    
           result = {
        "Status of schema check": "Pass"

    } 
    
print(result)


#compare using compare function
diff_df = src.compare(tgt)
#print(diff_df)

mismatched_cols = src.ne(tgt).any()
diff_cols = src.loc[:, mismatched_cols]
#print(diff_cols)

# find duplicates

scr_dup = src[src["Id"].duplicated()]
#print(scr_dup)

#below also works
#scr_dup = src[src.duplicated(subset="Id")]

#check nulls
# check for entier DF
src_null = src.isna().any()
#check null for specific dol, find a Id where that column is null
src_null1 = src[src["Team"].isna()].loc[:,"Id"]
print(src_null1)

# just get the count 
src_null2= src["Team"].isna().sum()
#print(src_null2)

# below idea can be used for schema comparision, get column name from information_schema,
#convert it to set value, and then do minus. check if lenth is 0 or not. 
# just connsider column_name in place of Id
id_col1 = set(src["Id"])
#print(id_col1)
id_col2 = set(tgt["Id"])
#print(id_col2)
non_matching_id = id_col1-id_col2
print(len(non_matching_id))

# below is to create a dataframe from set value. create a dict variable with column name and value (list of set value). 
#assign that dict varicable to DataFrame function.
#df_diff_schema = pd.DataFrame({"Id_not_matching": list(non_matching_id)})
#print(df_diff_schema)

# below is to create a dataframe from set. just convert it to list and then use DataFrame function.
# rename it as per required column name
df_diff_schema = pd.DataFrame(list(non_matching_id))
df_diff_schema = df_diff_schema.rename(columns={0: "missing_id"})
print(df_diff_schema)

# check if accepted values are present in column
print(src["Id"].isin([1,2]))

# check if values present in one column of df is present in other column of df
print(src["Id"].isin([tgt["Id"]]))
  



