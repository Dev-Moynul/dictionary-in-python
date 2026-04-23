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