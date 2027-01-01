import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "business.db"


def get_database_schema():
    connection = sqlite3.connect(DB_PATH)

    tables = connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

    schema_info = ""

    for table in tables:
        table_name = table[0]

        columns = connection.execute(
            f"PRAGMA table_info({table_name})"
        ).fetchall()

        schema_info += f"\nTable: {table_name}\n"

        for column in columns:
            schema_info += f"Column: {column[1]} | Type: {column[2]}\n"

        sample_rows = connection.execute(
            f"SELECT * FROM {table_name} LIMIT 3"
        ).fetchall()

        schema_info += f"Sample Rows: {sample_rows}\n"

    connection.close()

    return schema_info


if __name__ == "__main__":
    print(get_database_schema())
