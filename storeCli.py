import json
with open("store.json",mode="r",encoding="utf-8") as storeData:
    data=json.load(storeData)
print(type(data))
print(data.keys())

print(data["store"])
print(type(data["store"]))
print(data["products"][2]["price"])
for product in data["products"]:
    print(f"{product['name']} - {product['price']}")

total_stock=0
for product in data["products"]:
    total_stock+=product["stock"]
print(total_stock)
total=0
for product in data["products"]:
    value=product['price']*product['stock']
    total+=value
    print(f"{product['name']}:  {product['price']} x {product['stock']} = {value}")

print(total)

for product in data["products"]:
    if product["stock"]==0:
        print(product["name"])

for product in data["products"]:
    if product["price"]>25000 and product["stock"]>0:
        print(product["name"])