from fastapi import APIRouter
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from models.model_order import AddProductsToOrder, OrderCreate, OrderUpdate
from services import services_orders as order_service
from config.connections import DatabaseConnection

router = APIRouter(tags=["Orders"])
myphBD = DatabaseConnection()

@router.get("/orders")
# Listado de pedidos
def get_orders():
    return order_service.get_orders(myphBD)

@router.post("/order/add-products/{id}")
# Agregar un productos a un pedido
def post_add_products(id: int, body: AddProductsToOrder):
    return order_service.add_products_to_order(myphBD, id, body.products)

@router.get("/order/{id}")
def get_order_by_id(id : int):
    return order_service.get_order_by_id(myphBD, id)

@router.post("/orders")
def post_order(body: OrderCreate):
    new_order = order_service.add_new_order(myphBD, body)
    return JSONResponse (
        content={"message": "Nueva orden creada", "id": jsonable_encoder(new_order)},
        status_code=201
    )

@router.put("/order/{id}")
def update_order_by_id(cambios: OrderUpdate, id : int):
    order_service.update_order_by_id(myphBD, id, cambios)
    return JSONResponse(
            content={"message": "Pedido actualizado correctamente"},
            status_code=200
        )
        
@router.delete("/order/{id}")
def delete_order_by_id(id : int):
    order_service.delete_order_by_id(myphBD, id)
    return JSONResponse(
        content={"message": "Pedido eliminado correctamente"},
        status_code=200
    )



