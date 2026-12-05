
from config.connections import DatabaseConnection
from models.product import Product 
from database import database

def get_products(myphBD: DatabaseConnection):
    return database.get_product_list(myphBD)