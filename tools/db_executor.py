import sqlite3
from pathlib import Path

from tools.sql_validator import validate_sql

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "business.db"


def execute_sql(query: str):
    if not validate_sql(query):
        return {
            "success": False,
            "error": "Unsafe SQL query blocked!"
        }

    try:
        connection = sqlite3.connect(
            DB_PATH.as_uri() + "?mode=ro",
            uri=True
        )

        try:
            cursor = connection.execute(query)

            if cursor.description is None:
                return {
                    "success": False,
                    "error": "Query did not return data."
                }

            columns = [description[0] for description in cursor.description]
            rows = cursor.fetchall()

            return {
                "success": True,
                "columns": columns,
                "rows": rows
            }

        finally:
            connection.close()

    except sqlite3.Error as error:
        return {
            "success": False,
            "error": str(error)
        }


if __name__ == "__main__":
    query = """
    SELECT city, COUNT(*) AS customer_count
    FROM customers
    GROUP BY city
    ORDER BY customer_count DESC
    """

    result = execute_sql(query)
    print(result)
