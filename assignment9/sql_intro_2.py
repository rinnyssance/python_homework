# Assignment 9
# Task 5: SQL and Pandas Order Summary

import sqlite3
import pandas as pd

conn = None

try:
    # Connect to the lesson database
    conn = sqlite3.connect("../db/lesson.db")

    # Join line items and products
    query = """
        SELECT
            line_items.line_item_id,
            line_items.quantity,
            products.product_id,
            products.product_name,
            products.price
        FROM line_items
        JOIN products
        ON line_items.product_id = products.product_id
    """

    # Load SQL results into a DataFrame
    df = pd.read_sql_query(query, conn)

    # Calculate the total price of each line item
    df["total"] = df["quantity"] * df["price"]

    # Group and aggregate results by product
    summary = df.groupby("product_id").agg({
        "line_item_id": "count",
        "total": "sum",
        "product_name": "first"
    }).reset_index()

    # Sort by product name
    summary = summary.sort_values("product_name")

    # Display the results
    print(summary)

    # Export the order summary
    summary.to_csv("order_summary.csv", index=False)

    print("Order summary saved successfully.")

except (sqlite3.Error, pd.errors.DatabaseError) as e:
    print("Database error:", e)

finally:
    if conn is not None:
        conn.close()