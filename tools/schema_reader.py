import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "business.db"


def get_database_schema():

    connection = sqlite3.connect(DB_PATH)

    tables = connection.execute(
        """
        SELECT name, sql
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
        """
    ).fetchall()

    schema_info = ""

    for table_name, ddl in tables:

        schema_info += f"\nTABLE: {table_name}\n"

        # Actual CREATE TABLE statement
        schema_info += f"\nDDL:\n{ddl}\n"

        # Table columns
        columns = connection.execute(
            f'PRAGMA table_info("{table_name}")'
        ).fetchall()

        schema_info += "\nCOLUMNS:\n"

        for column in columns:
            schema_info += (
                f"Column: {column[1]} | "
                f"Type: {column[2]} | "
                f"Primary Key: {bool(column[5])}\n"
            )

        # Three sample rows
        sample_rows = connection.execute(
            f'SELECT * FROM "{table_name}" LIMIT 3'
        ).fetchall()

        schema_info += f"\n3 SAMPLE ROWS:\n{sample_rows}\n"
        schema_info += "\n" + "-" * 50 + "\n"

    connection.close()

    return schema_info


if __name__ == "__main__":
    print(get_database_schema())
