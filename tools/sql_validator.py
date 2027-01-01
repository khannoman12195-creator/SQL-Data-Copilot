import sqlglot
from sqlglot import exp


def validate_sql(query: str) -> bool:
    try:
        statements = sqlglot.parse(query, read="sqlite")

        # Only one SQL statement is allowed
        if len(statements) != 1:
            return False

        statement = statements[0]

        # Only SELECT, UNION and other read-only query structures
        if not isinstance(statement, exp.Query):
            return False

        # Reject commands that can modify database or connection state
        forbidden_nodes = (
            exp.Insert,
            exp.Update,
            exp.Delete,
            exp.Drop,
            exp.Create,
            exp.Alter,
            exp.Command,
        )

        for node in statement.walk():
            if isinstance(node, forbidden_nodes):
                return False

        return True

    except Exception:
        return False


if __name__ == "__main__":
    test_queries = [
        "SELECT * FROM customers",
        "SELECT city, COUNT(*) FROM customers GROUP BY city",
        "WITH city_data AS (SELECT city FROM customers) SELECT * FROM city_data",
        "SELECT * FROM customers; DROP TABLE customers",
        "DELETE FROM customers",
        "DROP TABLE customers",
        "UPDATE customers SET city = 'Pune'",
        "INSERT INTO customers VALUES (9, 'Test', 'test@gmail.com', 'Pune', '2026-01-01')",
        "PRAGMA table_info(customers)",
        "ATTACH DATABASE 'test.db' AS test"
    ]

    for query in test_queries:
        print(f"Query: {query}")
        print(f"Allowed: {validate_sql(query)}")
        print("-" * 50)
