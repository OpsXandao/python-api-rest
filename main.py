from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()

@app.get("/")
def home():
    return{"mensagem": "Api online"}

class Product(BaseModel):
        id: int
        name: str
        price: float

class ProductUpdate(BaseModel):
        name: str
        price: float

products = []

@app.post("/products")
def create_product(product: Product):
    products.append(product)
    return product

@app.get("/products")
def list_products():
    return products

@app.get("/products/{id_product}")
def get_product(id_product: int):
    for product in products:
        if product.id == id_product:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

@app.put("/products/{id_product}")
def update_product(id_product: int, data: ProductUpdate):
    for i, product in enumerate(products):
        if product.id == id_product:
            updated = Product(id=id_product, name=data.name, price=data.price)
            products[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{id_product}")
def delete_product(id_product: int):
    for i, product in enumerate(products):
        if product.id == id_product:
            products.pop(i)
            return {"mensagem": "Deleted Product"}
    raise HTTPException(status_code=404, detail="Product not found")
