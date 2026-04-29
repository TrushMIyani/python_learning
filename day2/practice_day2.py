num = [1,2,3,4]
print(num[0])


for n in num:
    print(n)

num.append(50)
print (num)    
num.remove(2)
print(num)


person= {
    "name":"Trushant",
    "age":34,
    "city":"mumbai"
}

print(person["name"])

for key,value in person.items():
    print(key,value)

student = [
{"name":"A","marks":40},
{"name":"B","marks":50},
{"name":"C","marks":70}

]
 

for i in student:
        if  i.get("marks") >= 50:
            print(i["name"]+" passed")


tables = ["customers", "orders", "products"]
for i in tables:
    print ("Processing table: "+i)


