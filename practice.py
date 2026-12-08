import calc


def detail(name,role="student",active=True):
   lol={
    "name" : name,
    "role" : role,
    "active":active
  }
   return lol
print(detail("ajay"))
print(calc.add(1,5))