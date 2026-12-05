from config.connections import DatabaseConnection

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