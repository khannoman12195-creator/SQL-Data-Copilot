from tools.chart_selector import create_chart


def generate_chart(columns, rows):
    chart = create_chart(columns, rows)

    if isinstance(chart, dict):
        return chart

    return chart


if __name__ == "__main__":
    columns = ["city", "customer_count"]

    rows = [
        ("Pune", 3),
        ("Mumbai", 2),
        ("Nashik", 2),
        ("Aurangabad", 1)
    ]

    chart = generate_chart(columns, rows)

    if hasattr(chart, "show"):
        chart.show()
    else:
        print(chart)
