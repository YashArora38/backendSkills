
# Parent Class->
class Vehicle:
  def __init__(self,brand,price):
    self.brand=brand
    self.price=price

  def show_details(self):
    print(f"Brand : {self.brand}")
    print(f"Price : {self.price}")



# Child Class ->

class Car(Vehicle):
  def __init__(self,brand,price,fuel):
    super().__init__(brand,price)
    self.fuel=fuel
  
  def show_fuel(self):
    print(f"Fuel Type:{self.fuel}")


c1 = Car("BMW", 5000000, "Petrol")
c2 = Car("Tata", 1500000, "Electric")

c1.show_details()
c1.show_fuel()

c2.show_details()
c2.show_fuel()
  


    
    