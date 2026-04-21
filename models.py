from db import connect

def get_products():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    return cursor.fetchall()
