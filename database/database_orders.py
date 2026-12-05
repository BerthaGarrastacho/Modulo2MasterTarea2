from config.connections import DatabaseConnection
from typing import List

def get_order_list(myphBD: DatabaseConnection):
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT o.id, o.client, o.facturation_date, o.payment_confirmed,
                op.product_id, p.name, p.price, op.units
            FROM orders o
            LEFT JOIN order_products op ON op.order_id = o.id
            LEFT JOIN products p ON p.id = op.product_id
            ORDER BY o.id, p.id;
        """)
        return cursor.fetchall()
    finally:
        cursor.close()

def order_exists(myphBD: DatabaseConnection, order_id: int) -> bool:
    cursor = myphBD.get_db_connection().cursor(dictionary=True)
    try:
        cursor.execute("SELECT 1 FROM orders WHERE id = %s", (order_id,))
        return cursor.fetchone() is not None
    finally:
        cursor.close()

def post_products_to_order(myphBD: DatabaseConnection, order_id: int, products):
    conn = myphBD.get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.executemany("""
            INSERT INTO order_products (order_id, product_id, units)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE units = units + VALUES(units)
        """, [(order_id, p.id_product, p.units) for p in products])
        conn.commit()
    finally:
        cursor.close()


def get_order_by_id(myphBD: DatabaseConnection, order_id: int):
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
        """, (order_id,))
        return cursor.fetchall()
    finally:
        cursor.close()


