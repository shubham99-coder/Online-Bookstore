from flask import Blueprint, request, jsonify, session
from config import get_db_connection
from werkzeug.security import generate_password_hash, check_password_hash

auth = Blueprint('auth', __name__)

@auth.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    first_name = data['first_name']
    last_name = data['last_name']
    email = data['email']
    password = data['password']
    phone = data.get('phone', '')

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    existing = cursor.fetchone()
    if existing:
        conn.close()
        return jsonify({"message": "Email already registered. Please log in."}), 409

    hashed_password = generate_password_hash(password)
    cursor.execute(
        "INSERT INTO users (first_name, last_name, email, password, phone) VALUES (%s, %s, %s, %s, %s)",
        (first_name, last_name, email, hashed_password, phone)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "User registered successfully"}), 201

@auth.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data['email']
    password = data['password']

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()
    conn.close()

    if user and check_password_hash(user['password'], password):
        session['user_id'] = user['user_id']
        session['user_name'] = user['first_name']
        return jsonify({
            "message": "Login successful",
            "user": user['first_name'],
            "user_id": user['user_id']
        }), 200

    return jsonify({"message": "Invalid email or password"}), 401