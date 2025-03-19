def get_sales_trends(connection, interval='daily'):
    cursor = connection.cursor()
    group_by = {
        'daily': "DATE(order_date)",
        'weekly': "YEAR(order_date), WEEK(order_date)",
        'monthly': "YEAR(order_date), MONTH(order_date)"
    }.get(interval, "DATE(order_date)")

    query = f"""
        SELECT {group_by} AS period, SUM(total_amount) AS sales
        FROM orders
        GROUP BY period
        ORDER BY period DESC
    """
    cursor.execute(query)
    result = cursor.fetchall()
    return [{"period": str(row[0]), "sales": float(row[1])} for row in result]

def get_top_selling_products(connection, limit=5):
    cursor = connection.cursor()
    query = """
        SELECT p.id, p.name, SUM(od.quantity) AS total_sold
        FROM order_details od
        INNER JOIN products p ON od.product_id = p.id
        GROUP BY p.id, p.name
        ORDER BY total_sold DESC
        LIMIT %s
    """
    cursor.execute(query, (limit,))
    result = cursor.fetchall()
    return [{"id": row[0], "name": row[1], "total_sold": row[2]} for row in result]

def get_order_details(connection, order_id):
    cursor = connection.cursor()
    query = """
        SELECT o.id, o.total_amount, o.order_date, c.name, c.email
        FROM orders o
        INNER JOIN customers c ON o.user_id = c.id
        WHERE o.id = %s
    """
    cursor.execute(query, (order_id,))
    order_info = cursor.fetchone()

    if not order_info:
        return None

    query_items = """
        SELECT p.name, od.quantity, od.price
        FROM order_details od
        INNER JOIN products p ON od.product_id = p.id
        WHERE od.order_id = %s
    """
    cursor.execute(query_items, (order_id,))
    items = cursor.fetchall()

    return {
        "id": order_info[0],
        "total_amount": float(order_info[1]),
        "order_date": order_info[2],
        "customer_name": order_info[3],
        "customer_email": order_info[4],
        "items": [{"product_name": row[0], "quantity": row[1], "price": float(row[2])} for row in items]
    }

# def get_customer_profiles(connection, search_query=None):
#     cursor = connection.cursor(dictionary=True)
#     if search_query:
#         query = """
#             SELECT 
#                 c.id, 
#                 c.name, 
#                 c.email, 
#                 COUNT(o.id) AS total_orders
#             FROM 
#                 customers AS c
#             LEFT JOIN 
#                 orders AS o ON c.id = o.customer_id
#             WHERE 
#                 c.name LIKE %s OR c.email LIKE %s
#             GROUP BY 
#                 c.id, c.name, c.email
#         """
#         search_term = f"%{search_query}%"
#         cursor.execute(query, (search_term, search_term))
#     else:
#         query = """
#             SELECT 
#                 c.id, 
#                 c.name, 
#                 c.email, 
#                 COUNT(o.id) AS total_orders
#             FROM 
#                 customers AS c
#             LEFT JOIN 
#                 orders AS o ON c.id = o.customer_id
#             GROUP BY 
#                 c.id, c.name, c.email
#         """
#         cursor.execute(query)

#     return cursor.fetchall()

def get_customer_profiles(connection, search_query=None):
    cursor = connection.cursor(dictionary=True)

    # Base query for customer profiles
    base_query = """
        SELECT 
            c.id AS customer_id, 
            c.name AS customer_name, 
            c.email AS customer_email, 
            COUNT(o.id) AS total_orders, 
            COALESCE(SUM(o.total_amount), 0) AS total_spent
        FROM customers AS c
        LEFT JOIN orders AS o ON c.id = o.user_id  -- Corrected column name
    """

    if search_query:
        base_query += """
            WHERE c.name LIKE %s OR c.email LIKE %s
        """
        base_query += " GROUP BY c.id, c.name, c.email"
        search_term = f"%{search_query}%"
        cursor.execute(base_query, (search_term, search_term))
    else:
        base_query += " GROUP BY c.id, c.name, c.email"
        cursor.execute(base_query)

    return cursor.fetchall()
