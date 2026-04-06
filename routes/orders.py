from flask import Blueprint, jsonify, request
from config import get_db_connection

orders = Blueprint('orders', __name__)

@orders.route('/place', methods=['POST'])
def place_order():
    data = request.get_json()
    user_id = data['user_id']
    delivery_address = data['delivery_address']
    items = data['items']

    total = sum(item['price'] * item['quantity'] for item in items)

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO orders (user_id, total_amount, delivery_address) VALUES (%s, %s, %s)",
        (user_id, total, delivery_address)
    )
    order_id = cursor.lastrowid

    for item in items:
        cursor.execute(
            "INSERT INTO order_items (order_id, book_id, quantity, price_at_purchase) VALUES (%s, %s, %s, %s)",
            (order_id, item['book_id'], item['quantity'], item['price'])
        )

    cursor.execute("DELETE FROM cart WHERE user_id = %s", (user_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Order placed successfully", "order_id": order_id}), 201

@orders.route('/user/<int:user_id>', methods=['GET'])
def get_user_orders(user_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM orders WHERE user_id = %s", (user_id,))
    result = cursor.fetchall()
    conn.close()
    return jsonify(result)