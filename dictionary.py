# dictionary 

student= {
    "name": "Sumit Kumar",
    "city": "Ranchi",
    "age": 22,
    "courses": ["Python", "Data Science", "Machine Learning"],
    "Roll no": 118
}

print(type(student))
print(student)
print(student["name"])
student["phone"] = "12345"
print(student)
student.pop("phone")
print(student)
print(student.get("name"))

print(student.keys())
print(student.values())
print(student.items())