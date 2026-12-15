import json
# Python to JSON use  -> json.dumps()
student = {
    "name": "Yash",
    "roll_no": 3550,
    "active": True
}

jayson=json.dumps(student)
print(type(jayson))

#JSON to python use -> json.loads()
laptop = '{"name": "Laptop", "price": 50000}'

work=json.loads(laptop)
print(work)
print(type(work))

# Nested JSON ->
dataNew = '''
{
    "products": [
        {"name": "Laptop", "price": 50000},
        {"name": "Mouse", "price": 1000},
        {"name": "Mobile", "price": 20000}
    ]
}
'''
prod=json.loads(dataNew)
print(prod)

print(type(prod))
print(type(prod["products"]))
print(type(prod["products"][0]))

print(prod["products"])

for item in prod["products"]:
    print(item["name"],item["price"])




data = '''
{
    "store": "Tech Store",
    "products": [
        {
            "id": 101,
            "name": "Laptop",
            "price": 50000,
            "stock": 10,
            "available": true
        },
        {
            "id": 102,
            "name": "Mouse",
            "price": 1000,
            "stock": 20,
            "available": true
        },
        {
            "id": 103,
            "name": "Mobile",
            "price": 20000,
            "stock": 5,
            "available": true
        },
        {
            "id": 104,
            "name": "Keyboard",
            "price": 2500,
            "stock": 0,
            "available": false
        }
    ]
}
'''
data=json.loads(data)
print(data["store"])
print(data["products"])
print(data["products"][0]["name"])
print(data["products"][2]["price"])
print(data["products"][3]["id"])
print(len(data["products"]))

