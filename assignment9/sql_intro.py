# Assignment 9
# Tasks 1-4: SQLite Database

import sqlite3


# Task 3: Insert functions
def add_publisher(cursor, name):
    cursor.execute("""
        INSERT OR IGNORE INTO publishers (name)
        VALUES (?)
    """, (name,))


def add_magazine(cursor, name, publisher_id):
    cursor.execute("""
        INSERT OR IGNORE INTO magazines
        (name, publisher_id)
        VALUES (?, ?)
    """, (name, publisher_id))


def add_subscriber(cursor, name, address):
    cursor.execute("""
        SELECT subscriber_id FROM subscribers
        WHERE name = ? AND address = ?
    """, (name, address))

    if cursor.fetchone() is None:
        cursor.execute("""
            INSERT INTO subscribers (name, address)
            VALUES (?, ?)
        """, (name, address))


def add_subscription(cursor, subscriber_id,
                     magazine_id, expiration_date):
    cursor.execute("""
        SELECT subscription_id FROM subscriptions
        WHERE subscriber_id = ? AND magazine_id = ?
    """, (subscriber_id, magazine_id))

    if cursor.fetchone() is None:
        cursor.execute("""
            INSERT INTO subscriptions
            (subscriber_id, magazine_id, expiration_date)
            VALUES (?, ?, ?)
        """, (subscriber_id, magazine_id, expiration_date))


conn = None

try:
    # Task 1: Connect to the database
    conn = sqlite3.connect("../db/magazines.db")
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    # Task 2: Create publishers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        )
    """)

    # Create magazines table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS magazines (
            magazine_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id)
                REFERENCES publishers(publisher_id)
        )
    """)

    # Create subscribers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )
    """)

    # Create subscriptions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            subscriber_id INTEGER NOT NULL,
            magazine_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id)
                REFERENCES subscribers(subscriber_id),
            FOREIGN KEY (magazine_id)
                REFERENCES magazines(magazine_id)
        )
    """)

    print("All four tables created successfully.")

    # Task 3: Populate tables
    add_publisher(cursor, "Nature Portfolio")
    add_publisher(cursor, "National Geographic")
    add_publisher(cursor, "Scientific American")

    add_magazine(cursor, "Nature", 1)
    add_magazine(cursor, "National Geographic", 2)
    add_magazine(cursor, "Scientific American", 3)

    add_subscriber(cursor, "Alice Johnson", "123 Oak Street")
    add_subscriber(cursor, "David Smith", "456 Maple Street")
    add_subscriber(cursor, "Maria Garcia", "789 Pine Street")

    add_subscription(cursor, 1, 1, "2027-12-31")
    add_subscription(cursor, 2, 2, "2027-06-30")
    add_subscription(cursor, 3, 3, "2027-09-30")

    conn.commit()

    print("Sample records inserted successfully.")

    # Task 4: Query 1 - All subscribers
    print("\nAll subscribers:")

    cursor.execute("SELECT * FROM subscribers")

    for row in cursor.fetchall():
        print(row)

    # Query 2 - Magazines sorted by name
    print("\nMagazines sorted by name:")

    cursor.execute("""
        SELECT * FROM magazines
        ORDER BY name
    """)

    for row in cursor.fetchall():
        print(row)

    # Query 3 - Magazines from one publisher
    print("\nMagazines published by Nature Portfolio:")

    cursor.execute("""
        SELECT magazines.name, publishers.name
        FROM magazines
        JOIN publishers
        ON magazines.publisher_id = publishers.publisher_id
        WHERE publishers.name = ?
    """, ("Nature Portfolio",))

    for row in cursor.fetchall():
        print(row)

    # Verify database record counts
    print("\nDatabase record counts:")

    for table in [
        "publishers",
        "magazines",
        "subscribers",
        "subscriptions"
    ]:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        print(f"{table}: {cursor.fetchone()[0]}")

    # Verify foreign key relationships
    cursor.execute("PRAGMA foreign_key_check")
    print("Foreign key violations:", cursor.fetchall())

except sqlite3.Error as e:
    print("Database error:", e)

finally:
    # Safely close the database
    if conn is not None:
        conn.close()