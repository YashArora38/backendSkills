# basic --->
number=[1,2,3,4]
squares=[num**2 for num in number]
print(squares)

# practice1 -->

nums=[1,2,3,4,5,6,7,8,9]
even=[num for num in nums if num%2==0]
print(even)

# practice2 -->
names=["ajay","rahul","yash"]
upper=[name.upper() for name in names]
print(upper)

# practice3 -->
students = [
    {"name": "Rahul", "marks": 85},
    {"name": "Aman", "marks": 35},
    {"name": "Yash", "marks": 92},
    {"name": "Ajay", "marks": 45}
]
top=[student["name"] for student in students if student["marks"]>60]
print(top)

