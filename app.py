from flask import Flask, render_template, jsonify
from routes.auth import auth
from routes.books import books
from routes.orders import orders
from routes.cart import cart
from dotenv import load_dotenv
import os

load_dotenv()

base_dir = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(base_dir, 'templates'),
    static_folder=os.path.join(base_dir, 'static')
)

app.secret_key = os.getenv("SECRET_KEY")

app.register_blueprint(auth, url_prefix='/auth')
app.register_blueprint(books, url_prefix='/books')
app.register_blueprint(orders, url_prefix='/orders')
app.register_blueprint(cart, url_prefix='/cart')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/signup')
def signup_page():
    return render_template('signup.html')

@app.route('/books-page')
def books_page():
    return render_template('books.html')

@app.route('/cart-page')
def cart_page():
    return render_template('cart.html')

# Handle all errors gracefully
@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Page not found"}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Internal server error", "details": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)