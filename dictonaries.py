student = {
    "name": "Rahul",
    "roll_no": 101,
    "marks": 85,
    "course": "CSE"
}
name =student.get("name")
print(name)
marks=student.update({"marks" : 95})
print(student.get("marks"))
student.update({"attendance" : "90"});
print(student)
for key,value in student.items():
  print(f"{key}:{value}")
print(student.get("mail"))