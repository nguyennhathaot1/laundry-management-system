# Laundry Management System

A Python-based laundry management application designed to digitize the daily operations of a small family-run laundry business.

**Project Status: Early development — Functional CLI prototype**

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
- **Received date and time validation:** Validate entered dates and times using Python's `datetime` module.
- **Automatic date and time entry:** Use the current system date and time when receiving an order.
- **Historical order entry:** Allow past received dates after user confirmation to accommodate forgotten orders.
- **Expected pickup validation:** Prevent expected pickup dates from being earlier than received dates.
- **Pickup scheduling:** Assign expected pickup periods (morning, noon, afternoon, or evening).
- **Temporary order storage:** Store orders as dictionaries in an in-memory Python list.
- **Order summary:** Display collected order information immediately after creating an order.

**Current limitations:**

- Orders are stored only in memory and disappear when the program closes.
- The View Orders, Update Orders, and Search Orders menu options are currently placeholders.
- Order status tracking, financial calculations, and database storage are not yet implemented.

## Technologies

- **Python:** Core application, command-line interface, input validation, and order management logic.
- **Python Standard Library (`datetime`):** Date and time parsing, formatting, and comparisons.
- **SQLite (planned):** Persistent database storage for orders and related information.
- **Git & GitHub:** Version control and project documentation.

## Development Roadmap

- [x] Implement interactive CLI navigation.
- [x] Implement basic order creation.
- [x] Validate received dates, times, and expected pickup dates.
- [x] Implement pickup period selection.
- [x] Store multiple orders temporarily in memory.
- [ ] Display stored orders through the View Orders menu.
- [ ] Improve customer name and laundry type validation.
- [ ] Assign unique order identifiers.
- [ ] Implement order updates and searching.
- [ ] Integrate SQLite for persistent storage.
- [ ] Implement order status tracking and date-based views.
- [ ] Add pricing, revenue calculations, and cash transaction tracking.

## About This Project

This project is being developed as a hands-on learning experience, combining Python programming with real-world business workflow analysis.

Development is incremental, beginning with a functional command-line interface and gradually introducing database management, business logic, and reporting.

The long-term goal is to create a practical management tool that reflects the daily operations of a real laundry business while strengthening my understanding of software development.