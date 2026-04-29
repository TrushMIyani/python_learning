students = [
    {"name": "A", "marks": 40},
    {"name": "B", "marks": 70},
    {"name": "C", "marks": 90}
]

passed = [s for s in students if s.get("marks") >50  ]
print(passed)

names = [n.get("name")  for n in students    ]
print (names)

max_marks = max ([n.get("marks")  for n in students   ])
print (max_marks)

max_marks1 =  max(students,key=lambda x: x["marks"])
print(max_marks1)

marks2 = [n.get("marks")  for n in students   ]
print( sorted(marks2,reverse=True)[1])