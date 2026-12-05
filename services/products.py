
from config.connections import DatabaseConnection
from models.product import Product, ProductCreate
from database import database_products

def get_products(myphBD: DatabaseConnection):
    return database_products.get_product_list(myphBD)

def get_product_by_id(myphBD: DatabaseConnection, id: int):
    return database_products.get_product_by_id(myphBD, id)

def add_new_product(myphBD: DatabaseConnection, producto: ProductCreate):
    return database_products.post_new_product(myphBD, producto)

def update_product_by_id(myphBD: DatabaseConnection, producto: ProductCreate, id: int):
    return database_products.put_product_by_id(myphBD, producto, id)

def delete_product_by_id(myphBD: DatabaseConnection, id: int):
    return database_products.delete_product_by_id(myphBD, id)