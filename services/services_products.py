
from fastapi import HTTPException
from database.cache.cache_products import ProductsBSTree, get_cache_products, reset_cache_tree
from models.model_product import Product, ProductCreate
from database import database_products

def get_products():
    return database_products.get_product_list()

def get_product_by_id(id: int, products_tree: ProductsBSTree = get_cache_products()):
    product = products_tree.search(id)
    if not product:
        product = database_products.get_product_by_id(id)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return database_products.get_product_by_id(id)

def add_new_product(producto: ProductCreate, products_tree: ProductsBSTree = get_cache_products()):
    new_product = database_products.post_new_product(producto)
    products_tree.add(new_product)
    return new_product

def update_product_by_id(producto: ProductCreate, id: int):
    if not database_products.get_product_by_id(id):
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    product = database_products.put_product_by_id(producto, id)
    reset_cache_tree()
    return product

def delete_product_by_id(id: int):
    if not database_products.get_product_by_id(id):
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    product = database_products.delete_product_by_id(id)
    reset_cache_tree()
    return product