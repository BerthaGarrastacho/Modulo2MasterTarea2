from typing import List
from config.connections import DatabaseConnection, get_database
from models.model_order import OrderCreate, OrderUpdate
from datetime import datetime

def get_order_list(myphBD: DatabaseConnection = get_database()):
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT o.id, o.client, o.created_date, o.facturation_date, o.payment_confirmed,
                op.product_id, p.name, p.description, p.stock, p.price, op.units
            FROM orders o
            LEFT JOIN order_products op ON op.order_id = o.id
            LEFT JOIN products p ON p.id = op.product_id
            ORDER BY o.id, p.id;
        """)
        return cursor.fetchall()
    finally:
        cursor.close()

def order_exists(id: int, myphBD: DatabaseConnection = get_database()) -> bool:
    cursor = myphBD.get_db_connection().cursor(dictionary=True)
    try:
        cursor.execute("SELECT 1 FROM orders WHERE id = %s", (id,))
        return cursor.fetchone() is not None
    finally:
        cursor.close()

def post_products_to_order(id: int, products, myphBD: DatabaseConnection = get_database()):
    conn = myphBD.get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.executemany("""
            INSERT INTO order_products (order_id, product_id, units)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE units = units + VALUES(units)
        """, [(id, p.id_product, p.units) for p in products])
        conn.commit()
    finally:
        cursor.close()

def post_del_products_to_order(id: int, products: List[int], myphBD: DatabaseConnection = get_database()):
    conn = myphBD.get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.executemany("""
            DELETE FROM order_products
            WHERE order_id = %s AND product_id = %s
        """, [(id, product_id) for product_id in products])
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()

def get_order_by_id(id: int, myphBD: DatabaseConnection = get_database()):
    cursor = myphBD.get_db_connection().cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT o.id, o.client, o.facturation_date, o.payment_confirmed,
                op.product_id, p.name, p.price, op.units
            FROM orders o
            LEFT JOIN order_products op ON op.order_id = o.id
            LEFT JOIN products p ON p.id = op.product_id
            WHERE o.id = %s
            ORDER BY p.id;
        """, (id,))
        return cursor.fetchall()
    finally:
        cursor.close()

def post_new_order(order: OrderCreate, myphBD: DatabaseConnection = get_database()):
    conn = myphBD.get_db_connection()
    cursor = conn.cursor()
    try: 
        cursor.execute("""
            INSERT INTO orders (client, created_date, facturation_date, payment_confirmed)
            VALUES (%s, %s, %s, %s)
            """, (order.client, datetime.now(), datetime.now(), False))
        order_id = cursor.lastrowid

        conn.commit()
        return order_id
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()

def put_order_by_id(id: int, cambios: OrderUpdate, myphBD: DatabaseConnection = get_database()):
    conn = myphBD.get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            UPDATE orders
            SET client = COALESCE(%s, client),
                facturation_date = COALESCE(%s, facturation_date),
                payment_confirmed = COALESCE(%s, payment_confirmed)
            WHERE id = %s
        """, (cambios.client, cambios.facturation_date, cambios.payment_confirmed, id))
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()

def delete_order_by_id(id: int, myphBD: DatabaseConnection = get_database()):
    conn = myphBD.get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM order_products WHERE order_id = %s", (id,))
        cursor.execute("DELETE FROM orders WHERE id = %s", (id,))
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()

