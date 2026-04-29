num = [1,2,3]

result = list(map(lambda x:x*2 ,num))

print(result)


students = [
    {"name": "A", "marks": 40},
    {"name": "B", "marks": 70}
]

passed = list(filter(lambda x:x["marks"]>40  ,students))

print(passed)

nums1 = [5, 10, 15, 20]

print(list(filter( lambda x:x < 15 ,nums1)))

sorted_data = sorted(students,key= lambda x:x["marks"]  )
print(sorted_data)