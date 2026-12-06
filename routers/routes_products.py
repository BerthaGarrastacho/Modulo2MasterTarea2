from fastapi import APIRouter, HTTPException
from models.model_product import ProductCreate, Product
from fastapi.responses import JSONResponse
from services import services_products as product_service
from config.connections import DatabaseConnection


router = APIRouter( tags=["Products"])
myphBD = DatabaseConnection()

@router.get("/products")
def get_products():
    return product_service.get_products(myphBD)

@router.get("/product/{id}")
def get_product_by_id(id: int):
    producto = product_service.get_product_by_id(myphBD, id)
    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@router.post("/products")
def post_product(producto: ProductCreate):
    new_id = product_service.add_new_product(myphBD, producto)
    return JSONResponse (
        content={"message": "producto agregado", "id": new_id},
        status_code=201
    )

@router.put("/product/{id}")
def update_product_by_id(id: int, producto: ProductCreate):
    actualizado = product_service.update_product_by_id(myphBD, producto, id)
    if actualizado is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return JSONResponse (
            content={"message": "Producto actualizado correctamente", "id": id},
            status_code=200
        )

@router.delete("/product/{id}")
def delete_product_by_id(id : int):
    producto = product_service.delete_product_by_id(myphBD, id)
    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return JSONResponse (
        content={"message": "Producto Eliminado Correctamente", "id": id},
        status_code=200
    )


