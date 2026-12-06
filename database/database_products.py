from config.connections import DatabaseConnection
from models.model_product import Product, ProductCreate 

def get_product_list(myphBD: DatabaseConnection):
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT p.id, p.name, p.description, p.units, p.stock, p.price
            FROM products p
            ORDER BY p.id;
        """)
        return cursor.fetchall()
    finally:
        cursor.close()

def get_product_by_id(myphBD: DatabaseConnection, id: int):
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT p.id, p.name, p.description, p.units, p.stock, p.price
            FROM products p
            WHERE p.id = %s;
        """, (id,))
        return cursor.fetchone()  
    finally:
        cursor.close()

def get_existing_product_ids(myphBD: DatabaseConnection, ids):
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor()
    try:
        marcadores = ", ".join(["%s"] * len(ids))
        cursor.execute(f"SELECT id FROM products WHERE id IN ({marcadores})", tuple(ids))
        return {fila[0] for fila in cursor.fetchall()}
    finally:
        cursor.close()

def post_new_product(myphBD: DatabaseConnection, producto: ProductCreate):
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor(dictionary=True)
    try:
        cursor.execute("""
        INSERT INTO products (name, description, units, stock, price)
            VALUES (%s, %s, %s, %s, %s)
        """, (producto.name, producto.description, producto.units, producto.stock, producto.price))
        return cursor.lastrowid
    finally:
        cursor.close()

def put_product_by_id(myphBD: DatabaseConnection, producto: ProductCreate, id: int):
    existente = get_product_by_id(myphBD, id)
    if existente is None:
        return None
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor(dictionary=True)
    try:
        cursor.execute("""
            UPDATE products
            SET name = %s, description = %s, units = %s, stock = %s, price = %s
            WHERE id = %s
        """, (producto.name, producto.description, producto.units,
              producto.stock, producto.price, id))
        mydbConnection.commit()
        return get_product_by_id(myphBD, id)
    finally:
        cursor.close()

def delete_product_by_id(myphBD: DatabaseConnection, id: int):
    producto = get_product_by_id(myphBD, id)
    if producto is None:
        return None
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor(dictionary=True)
    try:
        cursor.execute("DELETE FROM products WHERE id = %s", (id,))
        mydbConnection.commit()
        return producto
    finally:
        cursor.close()