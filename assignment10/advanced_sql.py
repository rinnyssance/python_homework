import sqlite3

conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()

# Task 1: Total price of the first five orders

query = """
SELECT orders.order_id,
       SUM(line_items.quantity * products.price) AS total_price
FROM orders
JOIN line_items
    ON orders.order_id = line_items.order_id
JOIN products
    ON line_items.product_id = products.product_id
GROUP BY orders.order_id
ORDER BY orders.order_id
LIMIT 5
"""

cursor.execute(query)

print("\nTask 1: First five order totals")

for row in cursor.fetchall():
    print(row)


# Task 2: Average order price for each customer

query = """
SELECT customers.customer_name,
       AVG(order_totals.total_price) AS average_order_price
FROM customers
LEFT JOIN (
    SELECT orders.customer_id,
           orders.order_id,
           SUM(line_items.quantity * products.price) AS total_price
    FROM orders
    JOIN line_items
        ON orders.order_id = line_items.order_id
    JOIN products
        ON line_items.product_id = products.product_id
    GROUP BY orders.order_id, orders.customer_id
) AS order_totals
    ON customers.customer_id = order_totals.customer_id
GROUP BY customers.customer_id, customers.customer_name
ORDER BY customers.customer_name
"""

cursor.execute(query)

print("\nTask 2: Average order prices")

for row in cursor.fetchall():
    print(row)


# Task 3: Create a new order using a transaction

print("\nTask 3: Creating a new order")

try:
    cursor.execute("BEGIN TRANSACTION")

    # Find the customer
    cursor.execute("""
        SELECT customer_id
        FROM customers
        WHERE customer_name = ?
    """, ("Perez and Sons",))

    customer_id = cursor.fetchone()[0]

    # Find the employee
    cursor.execute("""
        SELECT employee_id
        FROM employees
        WHERE first_name = ? AND last_name = ?
    """, ("Miranda", "Harris"))

    employee_id = cursor.fetchone()[0]

    # Find the five cheapest products
    cursor.execute("""
        SELECT product_id
        FROM products
        ORDER BY price ASC, product_id ASC
        LIMIT 5
    """)

    products = cursor.fetchall()

    # Create the new order
    cursor.execute("""
        INSERT INTO orders (customer_id, employee_id, date)
        VALUES (?, ?, DATE('now'))
    """, (customer_id, employee_id))

    order_id = cursor.lastrowid

    # Insert ten units of each product
    for product in products:
        cursor.execute("""
            INSERT INTO line_items
            (order_id, product_id, quantity)
            VALUES (?, ?, ?)
        """, (order_id, product[0], 10))

    conn.commit()

    print("Order created successfully:", order_id)

    # Display the newly created line items
    cursor.execute("""
        SELECT line_items.line_item_id,
               line_items.quantity,
               products.product_name
        FROM line_items
        JOIN products
            ON line_items.product_id = products.product_id
        WHERE line_items.order_id = ?
    """, (order_id,))

    for row in cursor.fetchall():
        print(row)

except Exception as error:
    conn.rollback()
    print("Transaction failed:", error)


# Task 4: Employees with more than five orders

query = """
SELECT employees.employee_id,
       employees.first_name,
       employees.last_name,
       COUNT(orders.order_id) AS order_count
FROM employees
JOIN orders
    ON employees.employee_id = orders.employee_id
GROUP BY employees.employee_id,
         employees.first_name,
         employees.last_name
HAVING COUNT(orders.order_id) > 5
ORDER BY order_count DESC
"""

cursor.execute(query)

print("\nTask 4: Employees with more than five orders")

for row in cursor.fetchall():
    print(row)

conn.close()