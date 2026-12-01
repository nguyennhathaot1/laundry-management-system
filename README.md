# Laundry Management System

A Python-based laundry management application designed to digitize the daily operations of a small family-run laundry business.

**Project Status: Early development — Functional CLI prototype with SQLite persistence**

## Background

This project is inspired by the real operational workflow of a family laundry shop.

Currently, daily operations rely primarily on handwritten records. Orders are organized into two categories:

- **New Orders (Đồ mới):** Laundry scheduled for processing during the day.
- **Previous Orders (Đồ cũ):** Completed laundry that customers have not yet collected.

Employees manually carry unfinished or uncollected orders forward to the following day's records.

Although this system works, it requires repetitive writing and makes searching, tracking, and reviewing historical orders more difficult.

## Project Goals

The Laundry Management System aims to:

- Digitize customer orders and laundry processing records.
- Track order progress from reception to completion and pickup.
- Reduce repetitive manual recordkeeping.
- Search and retrieve historical orders.
- Calculate daily revenue and track cash transactions.
- Provide a foundation for future business reporting.

## Current Features

The application currently supports:

- **Interactive CLI menu:** Navigate between five menu options with input validation.
- **Order creation:** Create multiple laundry orders during a single program session.
- **Customer name validation:** Reject empty names and normalize whitespace and capitalization.
- **Laundry type selection:** Choose Clothes, Bedding, Curtain, or Stuffed toys.
- **Laundry service selection:** Select Washing, Drying, and/or Stain removal, with validation against invalid or duplicate selections.
- **Received date and time validation:** Validate entered dates and times using Python's `datetime` module.
- **Automatic date and time entry:** Use the current system date and time when receiving an order.
- **Past and future received dates:** Require employee confirmation before accepting a received date outside the current day, accommodating forgotten orders and unusual scheduling needs.
- **Expected pickup validation:** Prevent expected pickup dates from being earlier than received dates.
- **Pickup scheduling:** Assign expected pickup periods (morning, noon, afternoon, or evening).
- **Persistent order storage:** Save orders to a local SQLite database using parameterized SQL statements and committed transactions.
- **Order identifiers:** Assign an integer primary key to each saved order through SQLite.
- **Order summary:** Display collected order information immediately after successfully saving an order.
- **View Orders:** Retrieve and display all saved orders from SQLite, including orders created during previous program sessions, with their IDs and order details.

**Current limitations:**

- Update Orders and Search Orders are still placeholders.
- View Orders currently displays all saved orders without date-based filtering.
- Order status tracking, service timestamps, pricing, revenue calculations, and payment tracking are not yet implemented.
- The application requires an initialized SQLite database. Automatic table initialization is not yet implemented.
- An in-memory list of current-session orders is still maintained, although SQLite provides persistent storage and powers View Orders.

## Technologies

- **Python:** Core application, command-line interface, input validation, and order management logic.
- **Python Standard Library (`datetime`):** Date and time parsing, formatting, and comparisons.
- **Python Standard Library (`sqlite3`):** Database connections, parameterized SQL queries, and transaction handling.
- **SQLite:** Local persistent storage and retrieval of laundry orders.
- **Git & GitHub:** Version control and project documentation.

## Running the Current Prototype

Python 3 is required. No third-party Python packages are needed.

From the project directory, initialize the database once if it does not already contain an `orders` table. Open Python (`python`) and run:

```python
import sqlite3

connection = sqlite3.connect("laundry_orders.db")
connection.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        customer_name TEXT,
        laundry_type TEXT,
        laundry_services TEXT,
        received_date TEXT,
        expected_pickup_date TEXT,
        expected_pickup_period TEXT
    )
""")
connection.commit()
connection.close()
```

Exit the Python interpreter, then launch the application from the same directory:

```bash
python main.py
```

The `laundry_orders.db` file stores orders locally. The current `test.py` is a development script for inspecting and deleting specific test records, not a database setup script. Do not run it against data you want to preserve.

## Development Roadmap

- [x] Implement interactive CLI navigation.
- [x] Implement basic order creation.
- [x] Improve customer name, laundry type, and service selection validation.
- [x] Validate received dates, times, and expected pickup dates.
- [x] Implement pickup period selection.
- [x] Integrate SQLite for persistent storage.
- [x] Assign unique order identifiers within the database.
- [x] Display saved orders through the View Orders menu.
- [ ] Implement order updates by ID and current status tracking.
- [ ] Record processing, folding, readiness, and pickup timestamps.
- [ ] Implement weight entry, suggested pricing, and manual price entry.
- [ ] Implement date-based order views and navigation.
- [ ] Implement order searching.
- [ ] Add fictional demonstration data and improve database initialization.
- [ ] Add daily revenue calculations, cash transaction tracking, and business reporting.

## About This Project

This project is being developed as a hands-on learning experience, combining Python programming with real-world business workflow analysis.

Development is incremental, beginning with a functional command-line interface and persistent database storage, then gradually introducing order status tracking, business logic, and reporting.

The long-term goal is to create a practical management tool that reflects the daily operations of a real laundry business while strengthening my understanding of software development.