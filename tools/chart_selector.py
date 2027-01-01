import plotly.express as px


def select_chart(columns, rows):

    if not columns or not rows:
        return {
            "chart_type": "empty",
            "chart_spec": {}
        }

    # Single numeric value = KPI Metric
    if len(columns) == 1 and len(rows) == 1:
        value = rows[0][0]

        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return {
                "chart_type": "metric",
                "chart_spec": {
                    "label": columns[0],
                    "value": value
                }
            }

    # Single-row result = Table
    if len(rows) == 1:
        return {
            "chart_type": "table",
            "chart_spec": {}
        }

    # Detect date column
    date_names = [
        "date", "order_date", "created_at",
        "month", "year", "timestamp"
    ]

    date_column = next(
        (
            col for col in columns
            if col.lower() in date_names
            or col.lower().endswith("_date")
        ),
        None
    )

    # Detect numeric columns
    numeric_columns = []

    for index, column in enumerate(columns):
        values = [row[index] for row in rows]
        non_null = [value for value in values if value is not None]

        if non_null and all(
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            for value in non_null
        ):
            numeric_columns.append(column)

    # Time series = Line chart
    if date_column and numeric_columns:
        return {
            "chart_type": "line",
            "chart_spec": {
                "x_column": date_column,
                "y_column": numeric_columns[0]
            }
        }

    # Category + number = Bar chart
    category_column = next(
        (
            col for col in columns
            if col not in numeric_columns and col != date_column
        ),
        None
    )

    if category_column and numeric_columns:
        return {
            "chart_type": "bar",
            "chart_spec": {
                "x_column": category_column,
                "y_column": numeric_columns[0]
            }
        }

    return {
        "chart_type": "table",
        "chart_spec": {}
    }


def create_chart(columns, rows):

    info = select_chart(columns, rows)

    chart_type = info["chart_type"]
    spec = info["chart_spec"]

    if chart_type == "bar":
        data = [dict(zip(columns, row)) for row in rows]
        return px.bar(
            data,
            x=spec["x_column"],
            y=spec["y_column"],
            title="Business Data Analysis"
        )

    if chart_type == "line":
        data = [dict(zip(columns, row)) for row in rows]
        return px.line(
            data,
            x=spec["x_column"],
            y=spec["y_column"],
            title="Business Trend Analysis",
            markers=True
        )

    return info


if __name__ == "__main__":
    columns = ["city", "customer_count"]
    rows = [
        ("Pune", 3),
        ("Mumbai", 2),
        ("Nashik", 2),
        ("Aurangabad", 1)
    ]

    print("Chart Specification:")
    print(select_chart(columns, rows))
