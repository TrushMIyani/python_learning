def greet():
    print("hello")

greet()


def greet_name(name):
    print("Hello ",name)

greet_name("Trushant")

def add(a,b):
    return a+b

print(add(5,3))

students = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"}
]

marks = [
    {"id": 1, "marks": 80},
    {"id": 2, "marks": 60}
]

def joined_data(students,marks):
    for s in students:
        for m in marks:
            if s["id"]==m["id"]:
                s["marks"]=m["marks"]
    return students      


new_students=joined_data(students,marks)

def max_marks(data):
    v_mark = []
    for s in data:
        v_mark.append(s["marks"])
    return max(v_mark)

def max_marks_lamda(data):
        return max(data,key=lambda x: x["marks"])
         
     
 
print(max_marks(joined_data(students,marks)))
print(max_marks_lamda(new_students))

            
