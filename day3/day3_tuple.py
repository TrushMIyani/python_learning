a = (1,2,3,4,5)
print(a)
print(a[0])
print(isinstance(a,tuple))

b = ("Trushant",50,70,90)
print(b[0])

for i in b:
    print(i)

l = [1,2,3,4,5,6]    
my_tuple = tuple(l)
print(my_tuple)

student = {"name": "A", "marks": 50}
student_tuple = tuple (student.items())
print(student_tuple)

students1 = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"}
]

marks = [
    {"id": 1, "marks": 80},
    {"id": 2, "marks": 60}
]

for s in students1:
    for m in marks:
        if s["id"]==m["id"]:
            s["marks"]=m["marks"]

score = []
for m in marks:
    score.append(m["marks"]) 

print(score)
print(max(score))

    

