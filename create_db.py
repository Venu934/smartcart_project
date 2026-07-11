import sqlite3

# Create (or open) SQLite database
conn = sqlite3.connect("smartcart.db")
cursor = conn.cursor()

# ==========================================================
# PRODUCTS TABLE
# ==========================================================
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    description TEXT,
    category TEXT,
    price REAL,
    image TEXT
)
""")

# ==========================================================
# ADMIN TABLE
# ==========================================================
cursor.execute("""
CREATE TABLE IF NOT EXISTS admin (
    admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT,
    profile_image TEXT
)
""")

# ==========================================================
# USERS TABLE
# ==========================================================
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
""")

# ==========================================================
# USER ADDRESSES TABLE
# ==========================================================
cursor.execute("""
CREATE TABLE IF NOT EXISTS user_addresses (
    user_id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    mobile TEXT NOT NULL,
    house_no TEXT NOT NULL,
    street TEXT NOT NULL,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    pincode TEXT NOT NULL,
    FOREIGN KEY(user_id) REFERENCES users(user_id)
)
""")

# ==========================================================
# ORDERS TABLE
# ==========================================================
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    razorpay_order_id TEXT,
    razorpay_payment_id TEXT,
    amount REAL,
    payment_status TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id)
)
""")

# ==========================================================
# ORDER ITEMS TABLE
# ==========================================================
cursor.execute("""
CREATE TABLE IF NOT EXISTS order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    product_name TEXT,
    quantity INTEGER,
    price REAL,
    FOREIGN KEY(order_id) REFERENCES orders(order_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
)
""")

# Save changes
conn.commit()

# Close connection
conn.close()

print("✅ smartcart.db created successfully!")
print("✅ All 6 tables created successfully!")