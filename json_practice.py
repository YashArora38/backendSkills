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
data = '''
{
    "products": [
        {"name": "Laptop", "price": 50000},
        {"name": "Mouse", "price": 1000},
        {"name": "Mobile", "price": 20000}
    ]
}
'''
prod=json.loads(data)
print(prod)

print(type(prod))
print(type(prod["products"]))
print(type(prod["products"][0]))

print(prod["products"])

for item in prod["products"]:
    print(item["name"],item["price"])



