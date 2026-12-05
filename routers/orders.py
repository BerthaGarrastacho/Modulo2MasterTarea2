from fastapi import APIRouter
from models.order import AddProductsToOrder
from services import orders as order_service
from config.connections import DatabaseConnection

router = APIRouter(tags=["Orders"])
myphBD = DatabaseConnection()

@router.get("/orders")
def get_products():
    return order_service.get_orders(myphBD)

@router.post("/order/{id}")
def post_add_products(id: int, body: AddProductsToOrder):
    return order_service.add_products_to_order(myphBD, id, body.products)

# @router.get("/order/{id}")
# def get_order_by_id(id : int):
#     return PlainTextResponse(f'order by id: {id}')

# @router.post("/orders")
# def post_order(order: Order):
#     return "post order"

# @router.put("/order/{id}")
# def update_order_by_id(order: Order, id : int):
#     return PlainTextResponse(f'update order by id: {id}')

# @router.delete("/order/{id}")
# def delete_order_by_id(id : int):
#     return PlainTextResponse(f'delete order by id: {id}')



