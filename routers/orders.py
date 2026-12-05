from fastapi import APIRouter
from models.order import Order
from fastapi.responses import PlainTextResponse

router = APIRouter(tags=["Orders"])

@router.get("/orders")
def get_orders():
    return "list of orders"

@router.get("/order/{id}")
def get_order_by_id(id : int):
    return PlainTextResponse(f'order by id: {id}')

@router.post("/orders")
def post_order(order: Order):
    return "post order"

@router.put("/order/{id}")
def update_order_by_id(order: Order, id : int):
    return PlainTextResponse(f'update order by id: {id}')

@router.delete("/order/{id}")
def delete_order_by_id(id : int):
    return PlainTextResponse(f'delete order by id: {id}')



