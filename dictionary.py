student = {
    "name": "Moynul",
    "age": 20,
    "dept": "CSE"
}
print(student["name"])
print(student)
print(student.keys())
print(student.values())
data=student.copy()
print(data)
data['dept']='Math'
print(data)
data['Village']='Ulipur'
print(data)
data.update({'versity' : 'IIUSTB'})
print(data)
data.popitem()
print(data)
data.pop('age')
print(data)

#Print all items using loop:

for x in student:
    print(student[x], end=', ') # only value print
    print(x,end=' ')  # only key print