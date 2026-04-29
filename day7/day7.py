import pandas as pd

data = {
    "id": [1, 2, 3],
    "name": ["A", "B", "C"]
}

df = pd.DataFrame(data)
print(df)

df1 = pd.read_csv("employees_src_Org.csv")
print("**** top 5 records *****")
print(df1.head())
print("**** column names *****")
print(df1.columns)
print("**** Row, column counts *****")
print(df1.shape)
print("**** Data type for each column *****")
print(df1.dtypes)
print("****Display column *****")
print(df1[["Id", "First_Name"]])
print("****Check Id column with condition*****")
print(df1["Id"]>5)
print("****Check Id column with condition, and apply that to entier dataframe *****")
print(df1[df1["Id"]>5])