from fastapi import APIRouter
from models.product import Product
from fastapi.responses import PlainTextResponse
from services import products as product_service
from config.connections import DatabaseConnection


router = APIRouter( tags=["Products"])
myphBD = DatabaseConnection()

@router.get("/products")
def get_products():
    return product_service.get_products(myphBD)

@router.get("/product/{id}")
def get_product_by_id(id : int):
    return PlainTextResponse(f'product by id: {id}')

@router.post("/products")
def post_product(producto: Product):
    return "post product"

@router.put("/product/{id}")
def update_product_by_id(producto: Product, id : int):
    return PlainTextResponse(f'update product by id: {id}')

@router.delete("/product/{id}")
def delete_product_by_id(id : int):
    return PlainTextResponse(f'delete product by id: {id}')


