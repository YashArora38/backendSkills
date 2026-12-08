def marks(*args):
  for arg in args:
    print(arg , end=" ")
marks(10,20,3)
print()

def students(**kwargs):
  for key,value in kwargs.items():
    print(f"{key}:{value}")

students(name="Ajay", age=18, course="CSE")