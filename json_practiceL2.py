import json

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
dat=json.loads(data)
lists=dat["products"]
for name in lists :
    print(name["name"])
for product in lists:
    print(product["name"] ,product["price"])