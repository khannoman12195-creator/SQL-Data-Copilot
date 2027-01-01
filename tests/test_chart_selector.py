from tools.chart_selector import select_chart


def test_single_row_returns_table():
    result = select_chart(
        ["product_name", "price"],
        [("Laptop", 55000)]
    )
    assert result["chart_type"] == "table"


def test_single_numeric_value_returns_metric():
    result = select_chart(
        ["total_sales"],
        [(55000,)]
    )
    assert result["chart_type"] == "metric"


def test_category_data_returns_bar_chart():
    result = select_chart(
        ["city", "customer_count"],
        [("Pune", 3), ("Mumbai", 2)]
    )
    assert result["chart_type"] == "bar"


def test_date_data_returns_line_chart():
    result = select_chart(
        ["order_date", "total_sales"],
        [("2026-01-12", 55000), ("2026-01-20", 50000)]
    )
    assert result["chart_type"] == "line"
