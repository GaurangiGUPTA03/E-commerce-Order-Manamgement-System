from flask import Flask, request, jsonify
import products_dao, orders_dao
from sql_connection import get_sql_connection

app = Flask(__name__)
connection = get_sql_connection()

@app.route('/')
def home():
    return "Welcome to the Electronics Store Management System API"

@app.route('/getProducts', methods=['GET'])
def get_products():
    products = products_dao.get_all_products(connection)
    return jsonify(products)

@app.route('/getLowStockProducts', methods=['GET'])
def get_low_stock_products():
    threshold = int(request.args.get('threshold', 5))
    products = products_dao.get_low_stock_products(connection, threshold)
    return jsonify(products)

@app.route('/getSalesTrends', methods=['GET'])
def sales_trends():
    interval = request.args.get('interval', 'daily')
    trends = orders_dao.get_sales_trends(connection, interval)
    return jsonify(trends)

@app.route('/getTopSellingProducts', methods=['GET'])
def top_selling_products():
    limit = int(request.args.get('limit', 5))
    products = orders_dao.get_top_selling_products(connection, limit)
    return jsonify(products)

@app.route('/getOrderDetails/<int:order_id>', methods=['GET'])
def order_details(order_id):
    details = orders_dao.get_order_details(connection, order_id)
    if not details:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(details)

@app.route('/getCustomerProfiles', methods=['GET'])
def get_customer_profiles():
    search_query = request.args.get('search')
    print(f"Search Query: {search_query}")  # Debugging log
    profiles = orders_dao.get_customer_profiles(connection, search_query)
    return jsonify(profiles)



    
if __name__ == "__main__":
    print("Starting Flask server for electronics store management system")
    app.run(port=5000, debug=True)

