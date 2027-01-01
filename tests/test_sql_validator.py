import pytest

from tools.sql_validator import validate_sql


@pytest.mark.parametrize(
    "query",
    [
        "SELECT * FROM customers",
        "SELECT city, COUNT(*) FROM customers GROUP BY city",
        "WITH data AS (SELECT * FROM customers) SELECT * FROM data",
    ],
)
def test_valid_select_queries(query):
    assert validate_sql(query) is True


@pytest.mark.parametrize(
    "query",
    [
        "DELETE FROM customers",
        "DROP TABLE customers",
        "UPDATE customers SET city = 'Pune'",
        "INSERT INTO customers VALUES (1, 'Test')",
        "SELECT * FROM customers; DROP TABLE customers",
        "PRAGMA table_info(customers)",
        "ATTACH DATABASE 'other.db' AS other",
    ],
)
def test_unsafe_queries_are_rejected(query):
    assert validate_sql(query) is False
