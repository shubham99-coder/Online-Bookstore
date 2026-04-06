from flask import Blueprint, jsonify, request
from config import get_db_connection

cart = Blueprint('cart', __name__)

@cart.route('/add', methods=['POST'])
def add_to_cart():
    data = request.get_json()
    user_id = data['user_id']
    book_id = data['book_id']
    quantity = data.get('quantity', 1)

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO cart (user_id, book_id, quantity) VALUES (%s, %s, %s)",
        (user_id, book_id, quantity)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Book added to cart"}), 201

@cart.route('/<int:user_id>', methods=['GET'])
def view_cart(user_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT cart.cart_id, cart.book_id, cart.quantity,
               books.title, books.author, books.price
        FROM cart
        JOIN books ON cart.book_id = books.book_id
        WHERE cart.user_id = %s
    """, (user_id,))
    result = cursor.fetchall()
    conn.close()
    return jsonify(result)

@cart.route('/remove/<int:cart_id>', methods=['DELETE'])
def remove_from_cart(cart_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM cart WHERE cart_id = %s", (cart_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Item removed from cart"}), 200

@cart.route('/update/<int:cart_id>', methods=['PUT'])
def update_cart(cart_id):
    data = request.get_json()
    quantity = data['quantity']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE cart SET quantity = %s WHERE cart_id = %s",
        (quantity, cart_id)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Cart updated successfully"}), 200