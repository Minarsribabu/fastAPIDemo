from fastapi import FastAPI
from models import Product
app = FastAPI()

@app.get("/")
def greet():
    return "Welcome, this is my first Task";

@app.get("/greet/{name}")
def greet_name(name: str):
    return f"Hello, {name}! Welcome to my first Task";s

prods = [
    Product(id=1, name="Product 1", description="Description 1", price=10.0, quantity=5),
    Product(id=2, name="Product 2", description="Description 2", price=20.0, quantity=10)
]

@app.get("/products")
def get_all_products():
    return prods

@app.get("/product/{id}")
def product_by_id(id: int):
    for prod in prods:
        if prod.id == id:
            return prod
    return {"message": "Product not found"}

@app.post("/product")
def add_product(product: Product):
    prods.append(product)
    return {"message": f"Product added successfully {product.name}"}

@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(prods)):
        if prods[i].id == id:
            prods[i] = product
            return {"message": f"Product updated successfully {product.name}"}
    return {"message": "Product not found"}

@app.delete("/product")
def delete_prod(id: int):
    for i in range(len(prods)):
        if prods[i].id == id:
            del_prod = prods[i]
            del prods[i]
            return {"message": f"Product deleted successfully {del_prod.name}"}
    return {"message": "Product not found"}