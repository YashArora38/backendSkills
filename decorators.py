# def start(func):
#   def wrap():
#     print("Checking security")

#     func()
#   return wrap

# def end(func):
#   def wrap():
#     func()
#     print("Security check completed")
    
#   return wrap

# @start
# @end
# def pay():
#   print("Payment successful")

# pay()

def calculate(func):
  def wrap(*args ,**kwargs):
    print("Calculating...")
    return(func(*args ,**kwargs))
  return wrap

@calculate
def add(a,b):
  return a+b

print(add(2,4))

