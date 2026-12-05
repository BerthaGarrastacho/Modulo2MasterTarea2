
from config.connections import DatabaseConnection
from fastapi import HTTPException
from database import database_orders

def get_orders(myphBD: DatabaseConnection):
    pedidos = database_orders.get_order_list(myphBD)
    orders = {}
    for pedido in pedidos:
        order = orders.get(pedido["id"])
        if order is None:
            order = {
                "id": pedido["id"],
                "client": pedido["client"],
                "facturation_date": pedido["facturation_date"],
                "payment_confirmed": pedido["payment_confirmed"],
                "products": [],
            }
            orders[pedido["id"]] = order
        if pedido["product_id"] is not None:
            order["products"].append({
                "id": pedido["product_id"],
                "name": pedido["name"],
                "price": pedido["price"],
                "units": pedido["units"],
            })
    return list(orders.values())

def add_products_to_order(myphBD: DatabaseConnection, order_id: int, products):
    if not database_orders.order_exists(myphBD, order_id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    database_orders.post_products_to_order(myphBD, order_id, products)
    return {
        "No. Orden": order_id,
        "Productos agregados": [p.model_dump() for p in products],
    }

# def get_orders_by_id(myphBD: DatabaseConnection, id: int):
#     return database_orders.get_order_by_id(myphBD,id)