from database.connection import get_connection


def get_sales_data():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT product, region, quantity, revenue, sale_date
        FROM sales
    """)

    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "product": row[0],
            "region": row[1],
            "quantity": row[2],
            "revenue": row[3],
            "sale_date": row[4]
        }
        for row in rows
    ]

def get_sales_summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS total_orders,
            SUM(quantity) AS total_units,
            SUM(revenue) AS total_revenue,
            AVG(revenue) AS average_order_value
        FROM sales
    """)

    row = cursor.fetchone()
    conn.close()

    return {
        "total_orders": row[0],
        "total_units": row[1],
        "total_revenue": row[2],
        "average_order_value": row[3]
    }