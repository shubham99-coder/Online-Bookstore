# Online Bookstore Database

A full stack online bookstore web application built using:
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python Flask
- **Database:** MySQL

## Project Features
- User Registration and Login
- Browse and Search Books
- Shopping Cart
- Order Placement
- Payment Tracking
- Book Reviews

## Course
Database Management System (DBMS)

## Group Members
- Shubham Kumar Singh (Enrollment: 11717702724)
- Aditya Pratap Singh (Enrollment: 09717702724)

## Setup Instructions

### 1. Clone the repository
git clone https://github.com/yourusername/online-bookstore.git
cd online-bookstore

### 2. Create virtual environment
python -m venv venv
venv\Scripts\activate

### 3. Install packages
pip install flask mysql-connector-python python-dotenv werkzeug pymysql

### 4. Create .env file
Create a .env file with your MySQL credentials:
DB_HOST=127.0.0.1
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=bookstore_db
SECRET_KEY=bookstore_secret_key_2024

### 5. Setup database
Run the SQL script in MySQL Workbench

### 6. Run the application
python app.py

### 7. Open browser
http://127.0.0.1:5000