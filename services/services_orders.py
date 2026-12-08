from fastapi import HTTPException
from database import database_orders, database_products
from models.model_order import Order, OrderCreate, OrderUpdate
from models.model_product import Product
from database.cache.cache_orders import OrdersLinkedList, get_cache_orders
from datetime import datetime
from typing import List


def get_orders() -> List[Order]:
    pedidos = database_orders.get_order_list()
    orders = {}
    for pedido in pedidos:
        order = orders.get(pedido["id"])
        if order is None:
            order = Order(
                id=pedido["id"],
                client=pedido["client"],
                created_date=pedido["created_date"],
                facturation_date=pedido["facturation_date"],
                payment_confirmed=pedido["payment_confirmed"],
            )
            orders[pedido["id"]] = order
        if pedido["product_id"] is not None:
            order.products.append(Product(
                id=pedido["product_id"],
                name=pedido["name"],
                description=pedido["description"],
                units=pedido["units"],
                stock=pedido["stock"],
                price=pedido["price"],
            ))
    return list(orders.values())

def get_order_by_id(id: int, orders_linked_list: OrdersLinkedList = get_cache_orders()):
    order = orders_linked_list.get(orders_linked_list.get_order_index(id))
    if order is None:
        order = database_orders.get_order_list()
    if not database_orders.order_exists(id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return order

def add_new_order(order: OrderCreate, orders_linked_list: OrdersLinkedList = get_cache_orders()):
    order_id = database_orders.post_new_order(order)
    nuevo = Order(
        id=order_id,
        client=order.client,
        created_date=datetime.now(),
        payment_confirmed=False,
    )
    orders_linked_list.append(nuevo)
    return nuevo

def update_order_by_id(id: int, cambios: OrderUpdate,orders_linked_list: OrdersLinkedList = get_cache_orders()):
    if not database_orders.order_exists(id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    
    datos = cambios.model_dump(exclude_unset=True)
    if datos.get("payment_confirmed") is True:
        pedido = database_orders.get_order_by_id(id)
        tiene_productos = any(fila["product_id"] is not None for fila in pedido)
        if not tiene_productos:
            raise HTTPException(status_code=409,
                detail="No se puede confirmar un pedido sin productos")
    resultado = database_orders.put_order_by_id(id, cambios)
    orders_linked_list.update(id, datos)
    return resultado

def delete_order_by_id(id: int, orders_linked_list: OrdersLinkedList = get_cache_orders()):
    position = orders_linked_list.get_order_index(id)
    if not database_orders.order_exists(id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    resultado = database_orders.delete_order_by_id(id)
    orders_linked_list.remove(position)
    return resultado



def add_products_to_order(order_id: int, products):
    if not database_orders.order_exists(order_id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    ids = {p.id_product for p in products}
    existentes = database_products.get_existing_product_ids(ids)
    inexistentes = sorted(ids - existentes)
    if inexistentes:
        raise HTTPException(
            status_code=404,
            detail=f"Los productos {inexistentes} no existen",
        )

    database_orders.post_products_to_order(order_id, products)
    return {
        "No. Orden": order_id,
        "Productos agregados": [p.model_dump() for p in products],
    }

def del_products_to_order(order_id: int, products: List[int]):
    if not database_orders.order_exists(order_id):
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    filas = database_orders.get_order_by_id(order_id)
    en_pedido = {fila["product_id"] for fila in filas if fila["product_id"] is not None}

    eliminados = [p for p in products if p in en_pedido]
    no_encontrados = [p for p in products if p not in en_pedido]

    if eliminados:
        database_orders.post_del_products_to_order(order_id, eliminados)

    return {
        "message": "Proceso terminado",
        "eliminados": eliminados,
        "no_encontrados": no_encontrados,
    }
