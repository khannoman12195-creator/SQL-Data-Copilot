from tools.db_executor import execute_sql


def test_select_query_returns_data():
    result = execute_sql("SELECT * FROM customers")

    assert result["success"] is True
    assert len(result["columns"]) > 0
    assert len(result["rows"]) > 0


def test_update_query_is_blocked():
    result = execute_sql(
        "UPDATE customers SET city = 'Pune' WHERE customer_id = 1"
    )

    assert result["success"] is False
    assert "Unsafe SQL" in result["error"]


def test_invalid_table_returns_error():
    result = execute_sql("SELECT * FROM unknown_table")

    assert result["success"] is False
    assert result["error"] is not None
