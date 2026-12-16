import sqlite3

conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()

# Create products table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        price REAL NOT NULL
    )
""")

# Create line items table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS line_items (
        line_item_id INTEGER PRIMARY KEY,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        FOREIGN KEY (product_id)
            REFERENCES products(product_id)
    )
""")

# Insert sample products
cursor.executemany("""
    INSERT OR IGNORE INTO products
    (product_id, product_name, price)
    VALUES (?, ?, ?)
""", [
    (1, "Microscope Slides", 12.50),
    (2, "Cover Slips", 8.00),
    (3, "Sample Containers", 15.00)
])

# Insert sample order items
cursor.executemany("""
    INSERT OR IGNORE INTO line_items
    (line_item_id, product_id, quantity)
    VALUES (?, ?, ?)
""", [
    (1, 1, 3),
    (2, 2, 5),
    (3, 3, 2),
    (4, 1, 4),
    (5, 2, 6),
    (6, 3, 1)
])

conn.commit()
conn.close()

print("Lesson database populated successfully.")