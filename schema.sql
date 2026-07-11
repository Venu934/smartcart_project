DROP TABLE IF EXISTS admin;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS user_addresses;

-------------------------------------------------------
-- Admin Table
-------------------------------------------------------

CREATE TABLE admin (

    admin_id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,

    email TEXT UNIQUE,

    password BLOB,

    profile_image TEXT

);

-------------------------------------------------------
-- Users
-------------------------------------------------------

CREATE TABLE users (

    user_id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,

    email TEXT UNIQUE NOT NULL,

    password BLOB NOT NULL

);

-------------------------------------------------------
-- Products
-------------------------------------------------------

CREATE TABLE products (

    product_id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,

    description TEXT,

    category TEXT,

    price REAL,

    image TEXT

);

-------------------------------------------------------
-- Orders
-------------------------------------------------------

CREATE TABLE orders (

    order_id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER NOT NULL,

    razorpay_order_id TEXT,

    razorpay_payment_id TEXT,

    amount REAL,

    payment_status TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(user_id)
        REFERENCES users(user_id)

);

-------------------------------------------------------
-- Order Items
-------------------------------------------------------

CREATE TABLE order_items (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    order_id INTEGER,

    product_id INTEGER,

    product_name TEXT,

    quantity INTEGER,

    price REAL,

    FOREIGN KEY(order_id)
        REFERENCES orders(order_id),

    FOREIGN KEY(product_id)
        REFERENCES products(product_id)

);

-------------------------------------------------------
-- User Address
-------------------------------------------------------

CREATE TABLE user_addresses (

    user_id INTEGER PRIMARY KEY,

    full_name TEXT NOT NULL,

    mobile TEXT NOT NULL,

    house_no TEXT NOT NULL,

    street TEXT NOT NULL,

    city TEXT NOT NULL,

    state TEXT NOT NULL,

    pincode TEXT NOT NULL,

    FOREIGN KEY(user_id)
        REFERENCES users(user_id)

);