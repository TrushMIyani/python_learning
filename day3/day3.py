students = [
{"name": "Trushant", "marks":50},
{"name": "Rimpal", "marks":70},
{"name":"Aarya", "marks":100},
{"name":"Test Name1", "marks":40},
{"name":"Test Name2", "marks":None}
]

passed_student = []
failed_student = []
invalid_marks = []
summary = {
    "pass": 0,
    "fail": 0,
    "invalid": 0
}

for student in students:
     name= student["name"]
     marks=student["marks"]
     if isinstance(marks,int):
        if marks >=50:
          print(name,"pass")
          passed_student.append(name)
          summary["pass"] += 1
        elif marks <50:
          failed_student.append(name)
          summary["fail"]  +=1
          print(student["name"],"fail") 
     else:
        invalid_marks.append(name)
        summary["invalid"] +=1
        print (student["name"],"invalid marks")

print("passed students are ->",passed_student)
print("failed students are ->",failed_student)
print("Invalid marks students are ->",invalid_marks)
print("Total passed student - ",len(passed_student))
print("Total failed student - ",len(failed_student))
print("Total invalid marks student - ",len(invalid_marks))

print("summary as ",summary)

