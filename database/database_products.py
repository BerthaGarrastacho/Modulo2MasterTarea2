from config.connections import DatabaseConnection, get_database
from models.model_product import Product, ProductCreate 

def get_product_list(myphBD: DatabaseConnection = get_database()):
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT p.id, p.name, p.description, p.units, p.stock, p.price
            FROM products p
            ORDER BY p.id;
        """)
        return [Product(**fila) for fila in cursor.fetchall()]
    finally:
        cursor.close()

def get_product_by_id(id: int, myphBD: DatabaseConnection = get_database()):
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

def get_existing_product_ids(ids, myphBD: DatabaseConnection = get_database()):
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor()
    try:
        marcadores = ", ".join(["%s"] * len(ids))
        cursor.execute(f"SELECT id FROM products WHERE id IN ({marcadores})", tuple(ids))
        return {fila[0] for fila in cursor.fetchall()}
    finally:
        cursor.close()

def post_new_product(producto: ProductCreate, myphBD: DatabaseConnection = get_database()) -> Product:
    mydbConnection = myphBD.get_db_connection()
    cursor = mydbConnection.cursor(dictionary=True)
    try:
        cursor.execute("""
        INSERT INTO products (name, description, units, stock, price)
            VALUES (%s, %s, %s, %s, %s)
        """, (producto.name, producto.description, producto.units, producto.stock, producto.price))
        mydbConnection.commit()
        nuevo_id = cursor.lastrowid
    finally:
        cursor.close()
    return Product(id=nuevo_id, **producto.model_dump())

def put_product_by_id(producto: ProductCreate, id: int, myphBD: DatabaseConnection = get_database()):
    existente = get_product_by_id(id)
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
        return get_product_by_id(id)
    finally:
        cursor.close()

def delete_product_by_id(id: int, myphBD: DatabaseConnection = get_database()):
    producto = get_product_by_id(id)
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