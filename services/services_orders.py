from config.connections import DatabaseConnection
from fastapi import HTTPException
from database import database_orders, database_products
from models.model_order import OrderCreate, OrderUpdate
from typing import List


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

    ids = {p.id_product for p in products}
    existentes = database_products.get_existing_product_ids(myphBD, ids)
    inexistentes = sorted(ids - existentes)
    if inexistentes:
        raise HTTPException(
            status_code=404,
            detail=f"Los productos {inexistentes} no existen",
        )

    database_orders.post_products_to_order(myphBD, order_id, products)
    return {
        "No. Orden": order_id,
        "Productos agregados": [p.model_dump() for p in products],
    }

def del_products_to_order(myphBD: DatabaseConnection, order_id: int, products: List[int]):
    if not database_orders.order_exists(myphBD, order_id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    filas = database_orders.get_order_by_id(myphBD, order_id)
    en_pedido = {fila["product_id"] for fila in filas if fila["product_id"] is not None}

    eliminados = [p for p in products if p in en_pedido]
    no_encontrados = [p for p in products if p not in en_pedido]

    if eliminados:
        database_orders.post_del_products_to_order(myphBD, order_id, eliminados)

    return {
        "message": "Proceso terminado",
        "eliminados": eliminados,
        "no_encontrados": no_encontrados,
    }

def get_order_by_id(myphBD: DatabaseConnection, id: int):
    if not database_orders.order_exists(myphBD, id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    filas = database_orders.get_order_by_id(myphBD, id)
    order = {
        "id": filas[0]["id"],
        "client": filas[0]["client"],
        "facturation_date": filas[0]["facturation_date"],
        "payment_confirmed": filas[0]["payment_confirmed"],
        "products": [],
    }
    for pedido in filas:
        if pedido["product_id"] is not None:
            order["products"].append({
                "id": pedido["product_id"],
                "name": pedido["name"],
                "price": pedido["price"],
                "units": pedido["units"],
            })
    return order

def add_new_order(myphBD: DatabaseConnection, order: OrderCreate):
    order_id = database_orders.post_new_order(myphBD, order)
    return get_order_by_id(myphBD, order_id)

def update_order_by_id(myphBD, id: int, cambios: OrderUpdate):
    if not database_orders.order_exists(myphBD, id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    datos = cambios.model_dump(exclude_unset=True)
    if datos.get("payment_confirmed") is True:
        pedido = database_orders.get_order_by_id(myphBD, id)
        tiene_productos = any(fila["product_id"] is not None for fila in pedido)
        if not tiene_productos:
            raise HTTPException(status_code=409,
                detail="No se puede confirmar un pedido sin productos")
    return database_orders.put_order_by_id(myphBD, id, cambios)

def delete_order_by_id(myphBD: DatabaseConnection, id: int):
    if not database_orders.order_exists(myphBD, id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return database_orders.delete_order_by_id(myphBD, id)