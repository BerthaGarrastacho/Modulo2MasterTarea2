from fastapi import APIRouter
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from models.model_order import AddProductsToOrder, Order, OrderCreate
from services import services_orders as order_service
from config.connections import DatabaseConnection

router = APIRouter(tags=["Orders"])
myphBD = DatabaseConnection()

@router.get("/orders")
def get_products():
    return order_service.get_orders(myphBD)

@router.post("/order/{id}")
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

# @router.put("/order/{id}")
# def update_order_by_id(order: Order, id : int):
#     return order_service.update_order_by_id(myphBD, id, order)

# @router.delete("/order/{id}")
# def delete_order_by_id(id : int):
#     return order_service.delete_order_by_id(myphBD, id)



