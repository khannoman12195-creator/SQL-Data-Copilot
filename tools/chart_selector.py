import plotly.express as px


def select_chart(columns, rows):

    if not rows:
        return {"chart_type": "empty"}

    # Single value: metric card only for numeric values
    if len(columns) == 1 and len(rows) == 1:

        value = rows[0][0]

        if isinstance(value, (int, float)):
            return {
                "chart_type": "metric",
                "label": columns[0],
                "value": value
            }

        return {"chart_type": "table"}

    # Find date column
    date_columns = [
        "date",
        "order_date",
        "month",
        "created_at"
    ]

    date_column = next(
        (
            column for column in columns
            if column.lower() in date_columns
        ),
        None
    )

    # Find numeric column
    numeric_column = None

    for index, column in enumerate(columns):
        values = [row[index] for row in rows]

        if values and all(
            isinstance(value, (int, float))
            for value in values
            if value is not None
        ):
            numeric_column = column
            break

    if date_column and numeric_column:
        return {
            "chart_type": "line",
            "x_column": date_column,
            "y_column": numeric_column
        }

    if len(columns) >= 2 and numeric_column:
        return {
            "chart_type": "bar",
            "x_column": columns[0],
            "y_column": numeric_column
        }

    return {"chart_type": "table"}


def create_chart(columns, rows):

    chart_info = select_chart(columns, rows)

    if chart_info["chart_type"] in ["empty", "metric", "table"]:
        return chart_info

    data = [
        dict(zip(columns, row))
        for row in rows
    ]

    if chart_info["chart_type"] == "bar":

        figure = px.bar(
            data,
            x=chart_info["x_column"],
            y=chart_info["y_column"],
            title="Business Data Analysis"
        )

    elif chart_info["chart_type"] == "line":

        figure = px.line(
            data,
            x=chart_info["x_column"],
            y=chart_info["y_column"],
            title="Business Trend Analysis",
            markers=True
        )

    return figure


if __name__ == "__main__":

    columns = ["city", "customer_count"]

    rows = [
        ("Pune", 3),
        ("Mumbai", 2),
        ("Nashik", 2),
        ("Aurangabad", 1)
    ]

    chart = create_chart(columns, rows)

    if hasattr(chart, "show"):
        chart.show()
    else:
        print(chart)
