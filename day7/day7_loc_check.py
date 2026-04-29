import pandas as pd

df = pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["A", "B", "C"],
    "salary": [1000, 2000, 3000]
})

print(df)
print (df.loc[[0,1],["name","salary"]])
print (df.loc[:,["name","salary"]])
#print (df.loc[0,["id"]])
#print (df.loc[:,["id"]])
#print (df.loc[df["id"]>1])
#print ("***** get as below")
#print (df.get("id1"))
#print (df.loc[:,["id"]])
#print (df[df.get("id")>1])


#print(df.loc[df["id"]>1,["salary","name"]])