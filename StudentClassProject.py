class Student:
  def __init__ (self , name ,roll ,marks , course):
    self.name=name
    self.roll=roll
    self.marks=marks
    self.course=course

  def show_details(self):
    print(f"Name : {self.name}")
    print(f"Roll Number : {self.roll}")
    print(f"Marks : {self.marks}")
    print(f"Course : {self.course}")

  def check_result(self):
    if self.marks>=40:
      return("Pass")
    else:
      return("Fail")
  def update_marks(self,newMarks):
    self.marks=newMarks
  def get_details(self):
     record={
      "Name" : self.name,
      "rollno" : self.roll,
      "Marks":self.marks,
      "Course":self.course

    }
     return record

s1 = Student("Yash", 101, 85, "CSE")
s2 = Student("Rahul", 102, 35, "BBA")
s3 = Student("Aman", 103, 75, "CSE")

s1.show_details()

print(s2.check_result())

s2.update_marks(65)

print(s2.check_result())

print(s1.get_details())
  