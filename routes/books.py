from flask import Blueprint, jsonify, request
from config import get_db_connection

books = Blueprint('books', __name__)

@books.route('/', methods=['GET'])
def get_all_books():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM books")
        result = cursor.fetchall()
        conn.close()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@books.route('/<int:book_id>', methods=['GET'])
def get_book(book_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM books WHERE book_id = %s", (book_id,))
        book = cursor.fetchone()
        conn.close()
        if book:
            return jsonify(book)
        return jsonify({"message": "Book not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@books.route('/search', methods=['GET'])
def search_books():
    try:
        query = request.args.get('q', '')
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM books WHERE title LIKE %s OR author LIKE %s OR genre LIKE %s",
            (f'%{query}%', f'%{query}%', f'%{query}%')
        )
        result = cursor.fetchall()
        conn.close()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500