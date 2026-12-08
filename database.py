import sqlite3

def initialize_database():

    # Create the database file if it does not exist.
    connection = sqlite3.connect("laundry_orders.db")

    try:
        # Create the orders table only if it does not exist.
        # Existing tables and records remain unchanged.
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY,
                customer_name TEXT,
                laundry_type TEXT,
                laundry_services TEXT,
                received_date TEXT,
                expected_pickup_date TEXT,
                expected_pickup_period TEXT,
                status TEXT NOT NULL DEFAULT 'New',
                created_at TEXT,
                washing_started_at TEXT,
                stain_started_at TEXT,
                drying_started_at TEXT,
                folding_started_at TEXT,
                ready_for_pickup_at TEXT,
                picked_up_at TEXT,
                weight_kg REAL,
                final_price INTEGER,
                notes TEXT
            )
            """
        )

        connection.commit()

    finally:
        connection.close()