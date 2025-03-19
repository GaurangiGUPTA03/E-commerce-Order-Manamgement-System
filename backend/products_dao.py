def get_all_products(connection):
    cursor = connection.cursor()
    query = "SELECT id, name, price, description, quantity, category FROM products"
    cursor.execute(query)
    result = cursor.fetchall()
    return [
        {"id": row[0], "name": row[1], "price": float(row[2]), "description": row[3], "quantity": row[4], "category": row[5]}
        for row in result
    ]

def get_low_stock_products(connection, threshold=5):
    cursor = connection.cursor()
    query = "SELECT id, name, price, quantity FROM products WHERE quantity <= %s"
    cursor.execute(query, (threshold,))
    result = cursor.fetchall()
    return [
        {"id": row[0], "name": row[1], "price": float(row[2]), "quantity": row[3]}
        for row in result
    ]

def insert_new_product(connection, product):
    cursor = connection.cursor()
    query = "INSERT INTO products (name, price, description, quantity, category) VALUES (%s, %s, %s, %s, %s)"
    data = (product['name'], product['price'], product['description'], product['quantity'], product['category'])
    cursor.execute(query, data)
    connection.commit()
    return cursor.lastrowid
