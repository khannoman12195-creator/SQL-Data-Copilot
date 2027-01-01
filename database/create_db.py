import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "business.db"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"


def create_database():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        schema = file.read()

    connection.executescript(schema)

    # Sample customers
    customers = [
        (1, "Rahul Sharma", "rahul@gmail.com", "Pune", "2026-01-10"),
        (2, "Amit Patil", "amit@gmail.com", "Mumbai", "2026-01-15"),
        (3, "Priya Desai", "priya@gmail.com", "Pune", "2026-02-05"),
        (4, "Sneha Joshi", "sneha@gmail.com", "Nashik", "2026-02-12"),
        (5, "Rohit Khan", "rohit@gmail.com", "Mumbai", "2026-03-01"),
        (6, "Neha Kulkarni", "neha@gmail.com", "Pune", "2026-03-18"),
        (7, "Arjun More", "arjun@gmail.com", "Aurangabad", "2026-04-02"),
        (8, "Pooja Shah", "pooja@gmail.com", "Nashik", "2026-04-15")
    ]

    # Sample products
    products = [
        (1, "Laptop", "Electronics", 55000, 10),
        (2, "Smartphone", "Electronics", 25000, 20),
        (3, "Headphones", "Accessories", 2000, 50),
        (4, "Keyboard", "Accessories", 1500, 30),
        (5, "Monitor", "Electronics", 12000, 15),
        (6, "Mouse", "Accessories", 800, 40)
    ]

    # Sample orders
    orders = [
        (1, 1, 1, 1, 55000, "2026-01-12"),
        (2, 2, 2, 2, 50000, "2026-01-20"),
        (3, 3, 3, 3, 6000, "2026-02-08"),
        (4, 4, 4, 2, 3000, "2026-02-15"),
        (5, 5, 5, 1, 12000, "2026-03-05"),
        (6, 6, 2, 1, 25000, "2026-03-20"),
        (7, 7, 6, 4, 3200, "2026-04-05"),
        (8, 8, 1, 1, 55000, "2026-04-18"),
        (9, 1, 3, 2, 4000, "2026-05-02"),
        (10, 2, 5, 2, 24000, "2026-05-10"),
        (11, 3, 2, 1, 25000, "2026-06-01"),
        (12, 4, 6, 3, 2400, "2026-06-12"),
        (13, 5, 4, 2, 3000, "2026-07-03"),
        (14, 6, 1, 1, 55000, "2026-07-15"),
        (15, 7, 3, 5, 10000, "2026-08-04"),
        (16, 8, 2, 2, 50000, "2026-08-19"),
        (17, 1, 5, 1, 12000, "2026-09-07"),
        (18, 2, 6, 5, 4000, "2026-09-22"),
        (19, 3, 1, 1, 55000, "2026-10-11"),
        (20, 4, 2, 1, 25000, "2026-10-25")
    ]

    connection.executemany(
        "INSERT OR IGNORE INTO customers VALUES (?, ?, ?, ?, ?)",
        customers
    )

    connection.executemany(
        "INSERT OR IGNORE INTO products VALUES (?, ?, ?, ?, ?)",
        products
    )

    connection.executemany(
        "INSERT OR IGNORE INTO orders VALUES (?, ?, ?, ?, ?, ?)",
        orders
    )

    connection.commit()
    connection.close()

    print("Database and sample data created successfully!")


if __name__ == "__main__":
    create_database()
