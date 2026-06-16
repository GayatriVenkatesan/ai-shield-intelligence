from fastapi import FastAPI
from models import Products
app=FastAPI()
@app.get("/")
def greet():
    return "welcome to our application"
products=[ 
    Products(id=1,name="phone",description="budget phone",price=99,quantity=10),
    Products(id=2,name="laptop",description="gaming laptop",price=999,quantity=6),
    Products(id=5,name="pen",description="a blue ink pen",price=1.99,quantity=100),
    Products(id=6,name="table",description="wodden table",price=199.99,quantity=20)
]
@app.get("/products")
def get_allproducts():
    return products
@app.get("/product/{id}")
def get_product_by_id(id:int):
    for product in Products:
        if product.id==id:
            return product
    return "product not found"