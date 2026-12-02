# Laundry Management System

A Python-based laundry management application designed to digitize the daily operations of a small family-run laundry business.

**Project status: Functional CLI prototype with SQLite persistence and order lifecycle management.**

## Background

This project is inspired by the real operational workflow of a family laundry shop.

Daily operations currently rely primarily on handwritten records. Orders are organized into two categories:

- **New Orders (Đồ mới):** Laundry scheduled for processing during the day.
- **Previous Orders (Đồ cũ):** Completed laundry that customers have not yet collected.

Employees manually carry unfinished or uncollected orders forward to the following day's records. Although this system works, it requires repetitive writing and makes searching, tracking, and reviewing historical orders more difficult.

## Project Goals

- Digitize customer orders and laundry processing records.
- Track order progress from reception to completion and pickup.
- Reduce repetitive manual recordkeeping.
- Search and retrieve historical orders.
- Introduce consistent pricing while allowing employees to handle special cases.
- Provide a foundation for revenue reporting and payment tracking.

## Current Features

### 1. Add New Orders

- Register multiple orders during a single program session.
- Validate and normalize customer names.
- Select one laundry type: Clothes, Bedding, Curtain, or Stuffed toys.
- Select one or more services: Washing, Drying, and Stain removal, with validation against invalid or duplicate selections.
- Record the actual received date and time using the current system time or manual input. Past dates require confirmation; future received timestamps are rejected.
- Record the expected pickup date and period (morning, noon, afternoon, or evening). Expected pickup dates cannot precede the received date.
- Automatically record the order creation timestamp and assign a unique database ID.
- Save orders to SQLite and display an order summary.

### 2. View Orders

- Retrieve the most recently registered order.
- Find an order by its unique ID.
- View today's orders, orders received on a specific date, or orders received within a date range.
- View all saved orders.
- Search by full or partial customer name, with whitespace normalization and case-insensitive matching that supports Vietnamese characters. Accents remain significant.
- Sort multiple-order results from oldest to newest or newest to oldest using the received timestamp, with the order ID as a secondary sorting criterion.
- Retrieve orders saved during previous program sessions.

### 3. Update Orders

- Select an existing order by ID and update its current status.
- Record washing, stain removal, drying, and optional folding start timestamps using the current system time or manual input.
- Validate selected services and prevent duplicate start timestamps.
- Enter laundry weight and calculate a suggested price based on laundry type and recorded services.
- Warn employees when selected services have no recorded start timestamp before pricing.
- Confirm the suggested price or manually enter a final price for special cases.
- Record order readiness and customer pickup timestamps.
- Add, replace, or delete order notes at any stage.

The application uses the following order statuses:

`New` · `Washing` · `Stain removal` · `Drying` · `Folding` · `Waiting for Pickup` · `Finished`

Processing stages depend on the selected services. Folding is optional. Confirming the final price marks an order as ready for pickup, and confirming pickup changes its status to `Finished`.

### 4. Automatic Database Initialization

- Create the local SQLite database and its 18-column `orders` table automatically when the application starts, if they do not already exist.
- Preserve existing records between sessions.
- Use parameterized SQL statements for data values and committed transactions for persistent updates.

## Pricing Logic

The application provides suggested prices based on the laundry shop's pricing rules.

| Laundry type or service | Suggested pricing |
| --- | --- |
| Clothes | 9,000 VND/kg, minimum 28,000 VND |
| Drying only | 8,000 VND/kg, minimum 18,000 VND |
| Bedding | 18,000 VND/kg |
| Curtain | 18,000 VND/kg |
| Stain removal | Manual pricing; minimum advertised charge of 10,000 VND per garment |
| Stuffed toys | Manual pricing based on size |

Drying-only pricing takes precedence over ordinary weight-based laundry pricing, except for special cases requiring manual pricing. Orders with a recorded stain removal start or a stuffed toys laundry type require manual pricing. Pricing is based on recorded services; employees may proceed after a warning if selected services have missing start timestamps. Washing and drying together are currently treated as a standard laundry package when automatic pricing applies.

Suggested prices are rounded to the nearest 1,000 VND using `Decimal` and `ROUND_HALF_UP`. For example, a 3.5 kg clothes order costs 31,500 VND before rounding and receives a suggested price of 32,000 VND.

Employees can override suggested prices, and manually entered prices are stored without automatic rounding. Weight input is limited to 0.001–1,000 kg, and manual prices must be whole numbers from 0 to 1,000,000,000 VND. These are technical input limits for the prototype.

## Technologies

- **Python 3:** Application logic, command-line interface, and input validation.
- **`datetime`:** Date and time parsing, formatting, and comparisons.
- **`decimal`:** Decimal arithmetic and price rounding.
- **`sqlite3` and SQLite:** Local persistent storage, SQL queries, and transaction handling.
- **Git & GitHub:** Version control and project documentation.

All Python dependencies are included in the standard library. No third-party packages are required.

## Running the Application

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Run:

```bash
python main.py
```

If your system uses `python3` instead, run `python3 main.py`.

The application automatically creates `laundry_orders.db` and the required table on first launch. No manual database initialization is needed for a fresh installation.

The main menu contains four options:

```text
1. Add New Orders
2. View Orders
3. Update Orders
4. Exit
```

The database is stored locally in the directory from which the application is launched. Existing records are retained when the program closes and restarts.

**Development note:** Automatic initialization does not migrate older database schemas. Back up existing data before making schema changes. Use a separate database for experimentation and testing.

## Demonstration Database (Optional)

The repository includes `demo/laundry_orders.db`, a sample SQLite database with 14 entirely fictional orders covering all seven order statuses, several received dates, repeat customers, different laundry types and services, suggested and manual prices, and example notes. No actual customer records are included. The sample dates are fixed from November 27 to December 2, 2026.

To explore the sample orders, start from the project directory and run:

```bash
cd demo
python ../main.py
```

The application opens the database in the current working directory, so this uses the demonstration database without accessing or replacing the main working database. Use `python3` instead of `python` if necessary.

Suggested walkthrough:

- View Orders → View all orders, then choose a sorting direction.
- Search by customer name using `Nguyễn Minh An` to find two example orders.
- View orders on `02/12/26` to explore a sample day's records. Today's Orders only shows orders received on the actual current date.
- Update Orders → ID `14` to try processing a new drying-only order, entering weight and price, and confirming pickup.

Changes made in demo mode persist in the demonstration database. To restore its original contents, exit the application and restore a clean copy of the published demo file. To use a fresh working database instead, return to the project directory (`cd ..`) and run `python main.py`.

Keep real customer databases private. Only the fictional demonstration database should be published in the repository.

## Current Limitations

- The application is a local, single-user command-line prototype.
- View Orders retrieves all matching records without pagination.
- Service timestamps record when processing starts, not when individual services finish. Employees confirm overall completion through pricing.
- Chronological validation between individual processing stages is not yet comprehensive. Folding can be recorded before all selected service start timestamps have been entered.
- Order correction workflows, revenue reports, and separate payment tracking are not yet implemented.
- The code is currently concentrated in `main.py`, with repeated logic that can be refactored into reusable functions and modules.

## Development Roadmap

- [x] Implement interactive CLI navigation and order creation.
- [x] Validate customer details, laundry types, services, and dates.
- [x] Integrate SQLite persistence and automatic database initialization.
- [x] Assign unique order identifiers.
- [x] Implement order retrieval, customer-name searching, date filtering, and chronological sorting.
- [x] Implement order updates and current status tracking.
- [x] Record processing, folding, readiness, and pickup timestamps.
- [x] Implement weight-based suggested pricing, rounding, and manual price overrides.
- [x] Implement order note management.
- [ ] Refactor repeated logic and organize the application into separate modules.
- [ ] Improve validation, order correction workflows, and automated testing.
- [x] Add fictional demonstration data.
- [ ] Add pagination and more operational order views.
- [ ] Implement daily revenue reporting and separate cash/payment tracking.
- [ ] Explore a graphical or web-based interface.

## About This Project

This project is being developed as a hands-on learning experience, combining self-directed Python learning with real-world business workflow analysis.

The business requirements and design decisions are informed by the day-to-day operations of a family laundry shop. Development is incremental, with AI assistance used for learning, implementation support, and code review.

The long-term goal is to build a practical management tool while strengthening my understanding of Python, relational databases, software design, and business application development.
