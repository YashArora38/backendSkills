class Product:
    def __init__(self,product_id,name,price,__stock):
        self.productID = product_id
        self.name =name
        self.price=price
        self.stock=__stock

    def __str__(self):
       return f"{self.productID} - {self.name} - {self.price} - {self.stock}"

    def get_stock(self):
        return self.stock

    def reduce_stock(self,quantity):
        self.stock-=quantity

    def add_stock(self,quantity):
        self.stock+=quantity

class User:
    def __init__(self,name,email,userId):
        self.name=name
        self.email=email
        self.userId=userId

class Customer(User):
    def __init__(self, name, email, userId,address):
        super().__init__(name, email, userId)
        self.address=address


class Cart(Product):
    def __init__(self):
        self.items=[]

    def addProduct(self,product,quantity):
        self.items.append({"product":product,"quantity":quantity})

    def calculate_total(self):
        total=0
        for item in self.items:
            product=item["price"]
            quantity=item["quantity"]

            total+=product*quantity

        return total




        








p1 = Product(101, "Laptop", 50000, 10)
p2 = Product(102, "Mouse", 1000, 20)

print(p1)

p1.reduce_stock(2)

print(p1.get_stock())