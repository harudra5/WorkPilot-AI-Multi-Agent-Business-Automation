from database.connection import get_connection


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT NOT NULL,
            region TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            revenue REAL NOT NULL,
            sale_date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        INSERT INTO sales (product, region, quantity, revenue, sale_date)
        VALUES
        ('Laptop', 'Hyderabad', 10, 500000, '2026-01-10'),
        ('Mobile', 'Bangalore', 20, 400000, '2026-01-15'),
        ('Tablet', 'Chennai', 15, 300000, '2026-02-05'),
        ('Laptop', 'Bangalore', 8, 400000, '2026-02-12'),
        ('Mobile', 'Hyderabad', 25, 500000, '2026-03-01')
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_tables()
    print("Sales table created successfully!")