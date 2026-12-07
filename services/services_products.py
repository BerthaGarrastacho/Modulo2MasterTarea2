
from fastapi import HTTPException
from models.model_product import Product, ProductCreate
from database import database_products

def get_products():
    return database_products.get_product_list()

def get_product_by_id(id: int):
    if not database_products.get_product_by_id(id):
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return database_products.get_product_by_id(id)

def add_new_product(producto: ProductCreate):
    return database_products.post_new_product(producto)

def update_product_by_id(producto: ProductCreate, id: int):
    if not database_products.get_product_by_id(id):
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return database_products.put_product_by_id(producto, id)

def delete_product_by_id(id: int):
    if not database_products.get_product_by_id(id):
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return database_products.delete_product_by_id(id)