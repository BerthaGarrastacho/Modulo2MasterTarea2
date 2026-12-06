
from config.connections import DatabaseConnection
from fastapi import HTTPException
from models.model_product import Product, ProductCreate
from database import database_products

def get_products(myphBD: DatabaseConnection):
    return database_products.get_product_list(myphBD)

def get_product_by_id(myphBD: DatabaseConnection, id: int):
    if not database_products.get_product_by_id(myphBD, id):
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return database_products.get_product_by_id(myphBD, id)

def add_new_product(myphBD: DatabaseConnection, producto: ProductCreate):
    return database_products.post_new_product(myphBD, producto)

def update_product_by_id(myphBD: DatabaseConnection, producto: ProductCreate, id: int):
    if not database_products.get_product_by_id(myphBD, id):
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return database_products.put_product_by_id(myphBD, producto, id)

def delete_product_by_id(myphBD: DatabaseConnection, id: int):
    if not database_products.get_product_by_id(myphBD, id):
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return database_products.delete_product_by_id(myphBD, id)