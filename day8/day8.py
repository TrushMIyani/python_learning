import pandas as pd

src = pd.read_csv("employees_src_Org.csv")
#print(src.head())

#print(src[src.duplicated()])

#print(src[src.duplicated(subset="Id")])

#print (src[(src["Id"]>11) & (src["Id"]< 15)])

#print(src.describe(include='object'))

#print(src["Id"].is_unique)
#id_series1 = src[["Id","First_Name"]]
#print(id_series1)
id_series = src["Id"]
print(id_series)
print(id_series.dtype)

id_list = []
for x in id_series:
    if x == 1:
        id_list.append(x)

print(id_list)
