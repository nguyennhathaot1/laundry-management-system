# ============================================================
# LAUNDRY MANAGEMENT SYSTEM
# Version: CLI prototype
#
# CURRENT FEATURES:
# - Interactive main menu with four options
# - Automatic SQLite database initialization
# - Persistent order registration and storage
# - Customer, laundry type and service input validation
# - Received date/time and expected pickup validation
# - Order searching, date filtering and chronological sorting
# - Washing, stain removal, drying and folding tracking
# - Automatic price calculation and manual price overrides
# - Order completion and customer pickup confirmation
# - Add, replace and delete order notes
#
# FUTURE IMPROVEMENTS:
# - Refactor repeated logic into reusable functions
# - Organize the application into separate modules
# - Improve order filtering and introduce pagination
# - Improve timestamp chronology validation
# - Add revenue reporting and payment tracking
# ============================================================

import sqlite3

from datetime import datetime, date

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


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


def show_menu():
    # Store function references using their corresponding menu indexes.
    # Index 0 is a placeholder.
    options = [None, option1, option2, option3, option4]

    # Keep displaying the menu until option 4 is selected.
    while True:
        print("")
        print("Welcome to the Laundry Shop!")
        print("===== LAUNDRY MANAGEMENT SYSTEM =====")
        print("1. Add New Orders")
        print("2. View Orders")
        print("3. Update Orders")
        print("4. Exit")

        number = input(
            "Type number 1-4 to choose an option: "
        ).strip()

        if number in ("1", "2", "3"):
            options[int(number)]()

        elif number == "4":
            options[int(number)]()
            break

        else:
            print("Invalid choice, please try again.")


# Global list of orders created during this program session.
# Each order is a dictionary; a list can contain multiple dictionaries.
# NOTE: This list resets when the program closes; SQLite records persist.
orders = []


def new_order():


    # ----- CUSTOMER NAME -----
    while True:
        customer_name = input("Enter customer name: ")

        # split() removes surrounding whitespace and separates words.
        # " ".join(...) rebuilds the name with single spaces between words.
        # title() changes word capitalization; it does NOT validate letters.
        # Example: "  nGUYỄN   nhật  " -> "Nguyễn Nhật".
        storage_customer_name = " ".join(customer_name.split()).title()

        # A blank or whitespace-only input becomes an empty string (falsy).
        # 'not' makes this condition True, so we ask for another name.
        if not storage_customer_name:
            print("Invalid input. Please enter a customer name and try again.")
            continue

        break


    # ----- LAUNDRY TYPE -----
    while True:
        laundry_type = input(
            "Laundry type (1, 2, 3, 4):\n"
            "1. Clothes\n"
            "2. Bedding\n"
            "3. Curtain\n"
            "4. Stuffed toys\n"
            "You can choose only one type, for example:\n"
            "1\n"
            "Choose here: "
        )
        laundry_type = laundry_type.strip()

        if laundry_type in ("1", "2", "3", "4"):
            break

        print("Please type in only 1, 2, 3 or 4!")

    type_names = {
        "1": "Clothes",
        "2": "Bedding",
        "3": "Curtain",
        "4": "Stuffed toys"
    }

    # Only one type is selected, so a direct dictionary lookup is enough.
    selected_type = type_names[laundry_type]

    # ----- LAUNDRY SERVICES -----
    # Keep asking until the employee enters a valid selection.
    while True:
        laundry_services = input(
            "Laundry services (1, 2, 3):\n"
            "1. Washing\n"
            "2. Drying\n"
            "3. Stain removal\n"
            "You can choose multiple services, for example:\n"
            "1 2 3\n"
            "Choose here: "
        )

        # Convert the input string into a list.
        # Example: "1 2 3" -> ["1", "2", "3"]
        # split() also handles multiple spaces.
        laundry_services = laundry_services.split()

        # An empty list is falsy.
        # 'not' reverses its truth value to True.
        # If nothing was entered, print an error and
        # restart the outer while loop using continue.
        if not laundry_services:
            print("Invalid input. Please enter your choices again.")
            continue

        # List of permitted service codes.
        # Each selected service must belong to this list.
        laundry_services_choices = ["1", "2", "3"]

        # Remember which services have already been encountered.
        # This list starts empty for every new input attempt.
        seen_services = []

        # Boolean flag (bien co logic).
        # Assume the selection is valid until we find
        # an invalid or duplicate service.
        valid = True

        # Visit each selected service, one element at a time.
        # The loop variable 'choice' receives the value
        # of the current element on each iteration.
        for choice in laundry_services:

            # CHECK 1: Is the current choice permitted?
            # If not, mark the entire selection invalid.
            # break exits ONLY this for loop.
            if choice not in laundry_services_choices:
                valid = False
                break

            # CHECK 2: Has this service already appeared?
            # If yes, mark the selection invalid and
            # stop checking the remaining elements.
            if choice in seen_services:
                valid = False
                break

            # Both checks passed.
            # Remember this service so future iterations
            # can detect if the same value appears again.
            seen_services.append(choice)

        # The for loop has now finished or been interrupted.
        # If valid is still True, all selected services
        # passed both checks.
        # This break exits the OUTER while True loop,
        # because we are no longer inside the for loop.
        if valid:
            break

        # This statement is reached only if valid is False.
        # After printing, the outer while loop starts again.
        # On the next attempt:
        # - A new input is requested.
        # - seen_services becomes an empty list again.
        # - valid is reset to True.
        print(
            "Invalid or duplicate service selection.\n"
            "Please try again, for example: 1 2 or 1 2 3"
        )


    # ----- CONVERT SERVICE CODES INTO NAMES -----
    # A dictionary maps each key (service code) to a value (service name).
    service_names = {
        "1": "Washing",
        "2": "Drying",
        "3": "Stain removal"
    }

    selected_services = []

    # Multiple services were selected, so convert each code in a for loop.
    for service in laundry_services:
        selected_services.append(service_names[service])
    
    # ----- RECEIVED DATE AND TIME -----
    # OUTER loop: repeat until a received date/time has been accepted.
    while True:
        received_date = input(
            "Enter received date and time (dd/mm/yy HH:MM) or press 1 to take in current date and time: "
        )

        # Shortcut: replace "1" with the computer's current local date and time.
        # For manual input, leave received_date unchanged and validate it below.
        if received_date == "1":
            received_date = datetime.now().strftime("%d/%m/%y %H:%M")

        try:
            # strptime() converts text into a datetime object.
            # Impossible dates/times (or unsupported formats) raise ValueError.
            # %H is the hour (00-23); %M is the minute (00-59).
            parsed_received_date = datetime.strptime(
                received_date, "%d/%m/%y %H:%M"
            )

            # datetime.now() includes time; .date() extracts only the date.
            today = datetime.now().date()

            # Business choice: a past date is allowed, because an employee
            # might be entering an order that was accidentally missed.
            if parsed_received_date.date() < today:

                # INNER loop: validate only the y/n confirmation answer.
                while True:
                    received_date_step1 = input(
                        "Received date is earlier than today, do you want to try again? (y/n): "
                    ).strip().lower()

                    if received_date_step1 in ("y", "n"):
                        break  # Exit INNER confirmation loop only.

                    # An invalid answer repeats the INNER loop, not date input.
                    print("Invalid input, press only 'y' or 'n' to proceed!")

                if received_date_step1 == "y":
                    # The inner loop has ended. This continue affects the
                    # OUTER received-date loop, asking for a different date.
                    continue

                # If the answer was "n", execution reaches the break below.

            # Reject future received dates and times.
            elif parsed_received_date > datetime.now():
                print("Received date cannot be in the future. Please try again.")
                continue

            # Accept today's date or a confirmed past date.
            break

        except ValueError:
            # The date/time could not be parsed, so the OUTER loop repeats.
            print("Invalid date or time. Please try again.")

    # strftime() formats the accepted datetime object as a storage string.
    # Keep date + exact received time together (YYYY-MM-DD HH:MM).
    storage_received_date = parsed_received_date.strftime("%Y-%m-%d %H:%M")

    # ----- EXPECTED PICKUP DATE -----
    # A date only; the approximate pickup period is entered separately.
    while True:
        expected_pickup_date = input(
            "Enter expected pickup date (dd/mm/yy) or press 1 to take in current date: "
        )

        if expected_pickup_date == "1":
            expected_pickup_date = datetime.now().strftime("%d/%m/%y")

        try:
            parsed_expected_pickup_date = datetime.strptime(
                expected_pickup_date, "%d/%m/%y"
            )

            # Both values are datetime objects, but only the received one
            # has an entered time. Compare their calendar dates instead.
            # This allows same-day pickup without midnight causing rejection.
            if parsed_expected_pickup_date.date() < parsed_received_date.date():
                # Business rule: pickup date must not precede receipt date.
                print("Expected pickup can't be earlier than received date.")
                # No break here: the loop automatically asks again.
            else:
                break  # Valid pickup date: exit this loop.

        except ValueError:
            print("Invalid date. Please try again.")

    storage_expected_pickup_date = parsed_expected_pickup_date.strftime("%Y-%m-%d")

    # ----- EXPECTED PICKUP PERIOD -----
    # These are labels for approximate periods, NOT exact clock times.
    while True:
        expected_pickup_period = input(
            "Enter expected pickup period (morning/noon/afternoon/evening): "
        )

        # strip() removes surrounding spaces; lower() ignores capitalization.
        if expected_pickup_period.strip().lower() in (
            "morning", "noon", "afternoon", "evening"
        ):
            # Normalize whitespace and capitalization before storing.
            expected_pickup_period = expected_pickup_period.strip().title()
            break
        else:
            print(
                "Please type in the correct pickup time as 'morning', 'noon', 'afternoon' or 'evening'"
            )

    # ----- ORDER CREATION TIMESTAMP -----
    # Record when the order is entered into the system.
    # This may differ from the actual received date and time.
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    # ----- STORE THE ORDER -----
    # A dictionary contains key:value pairs.
    # Store the information collected during order creation.
    order = {
        "Customer name": storage_customer_name,
        "Laundry type": selected_type,
        "Laundry services": selected_services,
        "Received date": storage_received_date,
        "Expected pickup date": storage_expected_pickup_date,
        "Expected pickup period": expected_pickup_period,
        "Status": "New",
        "Created at": created_at
    }

    # Convert the services list into text ONLY for SQLite storage.
    # Keep the list itself in the Python order dictionary.
    services_text = ", ".join(order["Laundry services"])

    # Connect to the existing SQLite database.
    connection = sqlite3.connect("laundry_orders.db")

    # Insert the eight initial values into the orders table.
    # SQLite automatically assigns the order ID.
    # The remaining nine columns will contain NULL until
    # their corresponding information is recorded.

    # Each ? corresponds to one value in the tuple below.
    # The column names and tuple values must follow the same order.
    connection.execute(
        """
        INSERT INTO orders (
            customer_name,
            laundry_type,
            laundry_services,

            received_date,
            expected_pickup_date,
            expected_pickup_period,

            status,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            order["Customer name"],
            order["Laundry type"],
            services_text,
            order["Received date"],
            order["Expected pickup date"],
            order["Expected pickup period"],
            order["Status"],
            order["Created at"]
        )
    )

    # Save the new order permanently.
    connection.commit()

    # Close the database connection.
    connection.close()

    # Only add the order to this session's list
    # after the database save succeeds.
    orders.append(order)

    # ----- DISPLAY THE NEW ORDER -----
    print("===== ORDER SUMMARY =====")
    print(f"Status: {order['Status']}")
    print(f"Customer name: {storage_customer_name}")
    print(f"Laundry type: {selected_type}")
    print(f"Laundry services: {services_text}")
    print(f"Received date: {storage_received_date}")
    print(f"Expected pickup date: {storage_expected_pickup_date}")
    print(f"Expected pickup period: {expected_pickup_period}")
    print(f"Created at: {created_at}")


def option1():
    # Interface for creating one or more orders.
    print("")
    print("===== ADD NEW ORDER =====")
    print("Welcome to the Add New Order screen!")

    # OUTER loop: ask whether to create an order or return to the menu.
    while True:
        new_order_step = input("Press 1 to add new order, 2 to return to menu. ")

        if new_order_step == "1":
            new_order()

            # INNER loop: allow additional orders after the first.
            while True:
                new_order_step = input("Press 1 to add more order, 2 to return to menu. ")

                if new_order_step == "1":
                    new_order()

                elif new_order_step == "2":
                    # return exits option1() entirely, not just this loop.
                    # Execution resumes in show_menu(), which called option1().
                    return

                else:
                    print("Try again.")

        elif new_order_step == "2":
            # Let the user confirm returning to the main menu or cancel.
            while True:
                enter = input("Enter to return to menu, else pressed 0 to go back. ")

                if enter == "":
                    return  # Exit option1() completely.

                elif enter == "0":
                    break  # Exit only this inner loop; ask again in outer loop.

                else:
                    print("Invalid choice. Press Enter or type 0.")

        else:
            print("Invalid choice, please try again!")


def display_order(order):

    print(f"===== ORDER #{order['id']} =====")
    print(f"Current status: {order['status']}")
    print(f"Customer name: {order['customer_name']}")
    print(f"Laundry type: {order['laundry_type']}")
    print(f"Laundry services: {order['laundry_services']}")
    print(f"Received date: {order['received_date']}")
    print(f"Expected pickup date: {order['expected_pickup_date']}")
    print(f"Expected pickup period: {order['expected_pickup_period']}")
    print(f"Created at: {order['created_at']}")

    # Map database column names to readable display labels.
    additional_fields = {
        "washing_started_at": "Washing started at",
        "stain_started_at": "Stain removal started at",
        "drying_started_at": "Drying started at",
        "folding_started_at": "Folding started at",
        "ready_for_pickup_at": "Ready for pickup at",
        "picked_up_at": "Picked up at",
        "weight_kg": "Weight (kg)",
        "final_price": "Final price (VND)",
        "notes": "Notes"
    }

    # Display additional information only when a value exists.
    # SQLite NULL values are returned to Python as None.
    for column, label in additional_fields.items():
        if order[column] is not None:
            print(f"{label}: {order[column]}")

    print("-" * 40)



def input_view_date(prompt):
    while True:
        entered_date = input(prompt).strip()

        if entered_date == "0":
            return None

        try:
            # Convert the input string into a date object.
            selected_date = datetime.strptime(
                entered_date, "%d/%m/%y"
            ).date()

        except ValueError:
            print("Invalid date. Use dd/mm/yy.")
            continue

        # Reject future received dates.
        if selected_date > date.today():
            print("Received date cannot be in the future.")
            continue

        return selected_date


def choose_sort_order():
    while True:
        print("1. Oldest first")
        print("2. Newest first")
        print("0. Cancel")

        choice = input("Choose here: ").strip()

        # ASC and DESC are SQL keywords.
        if choice == "1":
            return "ASC" # Ascending — oldest to newest

        elif choice == "2":
            return "DESC" # Descending — newest to oldest

        elif choice == "0":
            return None

        else:
            print("Invalid choice.")


def option2():

    # Open the database connection.
    connection = sqlite3.connect("laundry_orders.db")
    connection.row_factory = sqlite3.Row

    try:
        while True:
            print("===== VIEW ORDERS =====")
            print("1. Most recently created order")
            print("2. Find order by ID")
            print("3. Today's orders")
            print("4. Orders on a specific date")
            print("5. Orders within a date range")
            print("6. View all orders")
            print("7. Search by customer name")
            print("0. Return to main menu")

            choice = input("Choose here: ").strip()

            # Validate the selected option.
            if choice not in ("1", "2", "3", "4", "5", "6", "7", "0"):
                print("Invalid choice. Please try again.")
                continue

            # Return to the main menu.
            if choice == "0":
                return

            # ----- MOST RECENTLY CREATED ORDER -----
            if choice == "1":

                # Sort by creation timestamp from newest to oldest (DESC).
                # LIMIT 1 retrieves only the first matching record.
                order = connection.execute(
                    """
                    SELECT * FROM orders
                    ORDER BY created_at DESC, id DESC
                    LIMIT 1
                    """
                ).fetchone()

                if order is None:
                    print("No orders found.")
                else:
                    display_order(order)

                input("Press Enter to continue...")
                continue

            # ----- FIND ORDER BY ID -----
            elif choice == "2":

                order_id = input(
                    "Enter Order ID (0 to cancel): "
                ).strip()

                if order_id == "0":
                    continue

                # Validate the entered order ID.
                if not order_id.isdecimal():
                    print("Invalid Order ID.")
                    continue

                try:
                    order = connection.execute(
                        "SELECT * FROM orders WHERE id = ?",
                        (int(order_id),)
                    ).fetchone()

                except (ValueError, OverflowError):
                    print("Invalid Order ID.")
                    continue

                if order is None:
                    print("Order not found.")
                else:
                    display_order(order)

                input("Press Enter to continue...")
                continue

            # ----- TODAY'S ORDERS -----
            if choice == "3":

                # Convert today's date to YYYY-MM-DD format.
                today = date.today().isoformat()

                # Select the sorting direction.
                sort_order = choose_sort_order()

                if sort_order is None:
                    continue

                # Filter by calendar date and sort by full timestamp.
                saved_orders = connection.execute(
                    f"""
                    SELECT * FROM orders
                    WHERE substr(received_date, 1, 10) = ?
                    ORDER BY received_date {sort_order}, id {sort_order}
                    """,
                    (today,)
                ).fetchall()

            # ----- ORDERS ON A SPECIFIC DATE -----
            elif choice == "4":

                selected_date = input_view_date(
                    "Enter received date (dd/mm/yy, 0 to cancel): "
                )

                if selected_date is None:
                    continue

                # Select the sorting direction after validating the date.
                sort_order = choose_sort_order()

                if sort_order is None:
                    continue

                # Filter using the date portion of received_date.
                # Primary sorting criterion: full received timestamp.
                # Secondary sorting criterion: ID when timestamps are identical.
                saved_orders = connection.execute(
                    f"""
                    SELECT * FROM orders
                    WHERE substr(received_date, 1, 10) = ?
                    ORDER BY received_date {sort_order}, id {sort_order}
                    """,
                    (selected_date.isoformat(),)
                ).fetchall()

            # ----- ORDERS WITHIN A DATE RANGE -----
            elif choice == "5":

                start_date = input_view_date(
                    "Enter start date (dd/mm/yy, 0 to cancel): "
                )

                if start_date is None:
                    continue

                end_date = input_view_date(
                    "Enter end date (dd/mm/yy, 0 to cancel): "
                )

                if end_date is None:
                    continue

                # Prevent reversed date ranges.
                if end_date < start_date:
                    print("End date cannot be earlier than start date.")
                    continue

                # Select the sorting direction after validating both dates.
                sort_order = choose_sort_order()

                if sort_order is None:
                    continue

                # BETWEEN includes both the start and end dates.
                saved_orders = connection.execute(
                    f"""
                    SELECT * FROM orders
                    WHERE substr(received_date, 1, 10) BETWEEN ? AND ?
                    ORDER BY received_date {sort_order}, id {sort_order}
                    """,
                    (
                        start_date.isoformat(),
                        end_date.isoformat()
                    )
                ).fetchall()

            # ----- VIEW ALL ORDERS -----
            elif choice == "6":

                # Select the sorting direction.
                sort_order = choose_sort_order()

                if sort_order is None:
                    continue

                # Retrieve all orders without filtering.
                saved_orders = connection.execute(
                    f"""
                    SELECT * FROM orders
                    ORDER BY received_date {sort_order}, id {sort_order}
                    """
                ).fetchall()

            # ----- SEARCH BY CUSTOMER NAME -----
            elif choice == "7":

                customer_name = input(
                    "Enter customer name (0 to cancel): "
                )

                # Normalize whitespace before searching.
                customer_name = " ".join(customer_name.split())

                if customer_name == "0":
                    continue

                # Reject empty customer names.
                if not customer_name:
                    print("Customer name cannot be empty.")
                    continue

                # Select the sorting direction after validating the name.
                sort_order = choose_sort_order()

                if sort_order is None:
                    continue

                # Retrieve all orders in the selected sorting direction.
                all_orders = connection.execute(
                    f"""
                    SELECT * FROM orders
                    ORDER BY received_date {sort_order}, id {sort_order}
                    """
                ).fetchall()

                saved_orders = []

                # Perform case-insensitive partial name comparisons.
                # casefold() supports Vietnamese uppercase and lowercase letters.
                for order in all_orders:
                    if customer_name.casefold() in order["customer_name"].casefold():
                        saved_orders.append(order)

            # ----- DISPLAY MATCHING ORDERS -----

            # All multiple-order choices store their results
            # in the saved_orders list.
            if not saved_orders:
                print("No matching orders found.")

            else:
                for order in saved_orders:
                    display_order(order)

                # len() returns the number of matching records.
                print(f"Total orders: {len(saved_orders)}")

            input("Press Enter to continue...")


    finally:
        # Close the database connection when leaving the try block,
        # including normal returns and unhandled exceptions.
        connection.close()


def option3():
    print("===== UPDATE ORDER =====")

    # Open the database connection.
    connection = sqlite3.connect("laundry_orders.db")
    connection.row_factory = sqlite3.Row

    try:
        while True:
            order_id = input("Enter Order ID (0 to return): ").strip()

            if order_id == "0":
                return

            # Validate the order ID.
            if not order_id.isdecimal():
                print("Invalid Order ID. Please try again.")
                continue

            # Retrieve the selected order.
            try:
                order = connection.execute(
                    "SELECT * FROM orders WHERE id = ?",
                    (int(order_id),)
                ).fetchone()

            # Handle invalid IDs and integers exceeding SQLite's range.
            except (ValueError, OverflowError):
                print("Invalid Order ID.")
                continue
            

            # Check whether the order exists.
            if order is None:
                print("Order not found. Please try again.")
                continue

            # Convert stored service names into a list.
            selected_services = order["laundry_services"].split(", ")

            display_order(order)

            # ----- UPDATE MENU -----
            while True:
                print("===== UPDATE OPTIONS =====")
                print("1. Start Washing")
                print("2. Start Stain Removal")
                print("3. Start Drying")
                print("4. Start Folding")
                print("5. Enter Weight and Price")
                print("6. Confirm Pickup")
                print("7. Add or Edit Notes")
                print("8. Select another order")
                print("0. Return to main menu")

                selected_update = input("Select your choice: ").strip()

                # Validate the menu choice.
                if selected_update not in (
                    "1", "2", "3", "4", "5", "6", "7", "8", "0"
                ):
                    print("Invalid input, try again.")
                    continue

                # ----- START WASHING -----
                if selected_update == "1":

                    # Validate the selected service.
                    if "Washing" not in selected_services:
                        print("Washing is not selected for this order.")
                        continue

                    # Prevent duplicate timestamps.
                    if order["washing_started_at"] is not None:
                        print("Washing has already started.")
                        continue

                    # Prevent processing after folding or completion.
                    if order["status"] in (
                        "Folding", "Waiting for Pickup", "Finished"
                    ):
                        print("The order has passed the processing stage.")
                        continue

                    # ----- WASHING TIMESTAMP -----
                    while True:
                        washing_choice = input(
                            "1. Use current date and time\n"
                            "2. Manually enter date and time\n"
                            "Choose here: "
                        ).strip()

                        if washing_choice == "1":
                            parsed_washing_timestamp = datetime.now()

                        elif washing_choice == "2":
                            manual_washing_timestamp = input(
                                "Enter timestamp (dd/mm/yy HH:MM): "
                            )

                            try:
                                parsed_washing_timestamp = datetime.strptime(
                                    manual_washing_timestamp, "%d/%m/%y %H:%M"
                                )
                            
                            except ValueError:
                                print("Invalid date or time.")
                                continue

                        else:
                            print("Press 1 or 2 only.")
                            continue

                        # Reject future timestamps.
                        if parsed_washing_timestamp > datetime.now():
                            print("Timestamp cannot be in the future.")
                            continue

                        # Format the timestamp for SQLite storage.
                        washing_timestamp = parsed_washing_timestamp.strftime(
                            "%Y-%m-%d %H:%M"
                        )

                        # Reject timestamps earlier than receipt.
                        if washing_timestamp < order["received_date"]:
                            print("Washing cannot start before receipt.")
                            continue

                        break

                    # Update the status and washing timestamp.
                    connection.execute(
                        """
                        UPDATE orders
                        SET status = ?, washing_started_at = ?
                        WHERE id = ?
                        """,
                        ("Washing", washing_timestamp, int(order_id))
                    )

                    connection.commit()

                    # Retrieve the updated record.
                    order = connection.execute(
                        "SELECT * FROM orders WHERE id = ?",
                        (int(order_id),)
                    ).fetchone()

                    print("Washing timestamp saved successfully.")
                    display_order(order)

                # ----- START STAIN REMOVAL -----
                elif selected_update == "2":
                    
                    # Validate the selected service.
                    if "Stain removal" not in selected_services:
                        print("Stain removal is not selected for this order.")
                        continue

                    # Prevent duplicate timestamps.
                    if order["stain_started_at"] is not None:
                        print("Stain removal has already started.")
                        continue

                    # Prevent processing after folding or completion.
                    if order["status"] in (
                        "Folding", "Waiting for Pickup", "Finished"
                    ):
                        print("The order has passed the processing stage.")
                        continue

                    # ----- STAIN TIMESTAMP -----
                    while True:
                        stain_choice = input(
                            "1. Use current date and time\n"
                            "2. Manually enter date and time\n"
                            "Choose here: "
                        ).strip()

                        if stain_choice == "1":
                            parsed_stain_timestamp = datetime.now()

                        elif stain_choice == "2":
                            manual_stain_timestamp = input(
                                "Enter timestamp (dd/mm/yy HH:MM): "
                            )

                            try:
                                parsed_stain_timestamp = datetime.strptime(
                                    manual_stain_timestamp, "%d/%m/%y %H:%M"
                                )
                            
                            except ValueError:
                                print("Invalid date or time.")
                                continue

                        else:
                            print("Press 1 or 2 only.")
                            continue

                        # Reject future timestamps.
                        if parsed_stain_timestamp > datetime.now():
                            print("Timestamp cannot be in the future.")
                            continue

                        # Format the timestamp for SQLite storage.
                        stain_timestamp = parsed_stain_timestamp.strftime(
                            "%Y-%m-%d %H:%M"
                        )

                        # Reject timestamps earlier than receipt.
                        if stain_timestamp < order["received_date"]:
                            print("Stain removal cannot start before receipt.")
                            continue

                        break

                    # Update the status and stain removal timestamp.
                    connection.execute(
                        """
                        UPDATE orders
                        SET status = ?, stain_started_at = ?
                        WHERE id = ?
                        """,
                        ("Stain removal", stain_timestamp, int(order_id))
                    )

                    connection.commit()

                    # Retrieve the updated record.
                    order = connection.execute(
                        "SELECT * FROM orders WHERE id = ?",
                        (int(order_id),)
                    ).fetchone()

                    print("Stain removal timestamp saved successfully.")
                    display_order(order)

                # ----- START DRYING -----
                elif selected_update == "3":

                    # Validate the selected service.
                    if "Drying" not in selected_services:
                        print("Drying is not selected for this order.")
                        continue

                    # Prevent duplicate timestamps.
                    if order["drying_started_at"] is not None:
                        print("Drying has already started.")
                        continue

                    # Prevent processing after folding or completion.
                    if order["status"] in (
                        "Folding", "Waiting for Pickup", "Finished"
                    ):
                        print("The order has passed the processing stage.")
                        continue

                    # ----- DRYING TIMESTAMP -----
                    while True:
                        drying_choice = input(
                            "1. Use current date and time\n"
                            "2. Manually enter date and time\n"
                            "Choose here: "
                        ).strip()

                        if drying_choice == "1":
                            parsed_drying_timestamp = datetime.now()

                        elif drying_choice == "2":
                            manual_drying_timestamp = input(
                                "Enter timestamp (dd/mm/yy HH:MM): "
                            )

                            try:
                                parsed_drying_timestamp = datetime.strptime(
                                    manual_drying_timestamp, "%d/%m/%y %H:%M"
                                )

                            except ValueError:
                                print("Invalid date or time.")
                                continue

                        else:
                            print("Press 1 or 2 only.")
                            continue

                        # Reject future timestamps.
                        if parsed_drying_timestamp > datetime.now():
                            print("Timestamp cannot be in the future.")
                            continue

                        # Format the timestamp for SQLite storage.
                        drying_timestamp = parsed_drying_timestamp.strftime(
                            "%Y-%m-%d %H:%M"
                        )

                        # Reject timestamps earlier than receipt.
                        if drying_timestamp < order["received_date"]:
                            print("Drying cannot start before receipt.")
                            continue

                        break

                    # Update the status and drying timestamp.
                    connection.execute(
                        """
                        UPDATE orders
                        SET status = ?, drying_started_at = ?
                        WHERE id = ?
                        """,
                        ("Drying", drying_timestamp, int(order_id))
                    )

                    connection.commit()

                    # Retrieve the updated record.
                    order = connection.execute(
                        "SELECT * FROM orders WHERE id = ?",
                        (int(order_id),)
                    ).fetchone()

                    print("Drying timestamp saved successfully.")
                    display_order(order)


                # ----- START FOLDING -----
                elif selected_update == "4":

                    # Validate the current status.
                    if order["status"] in (
                        "New", "Waiting for Pickup", "Finished"
                    ):
                        print("Folding is not available at the current stage.")
                        continue

                    # Prevent duplicate timestamps.
                    if order["folding_started_at"] is not None:
                        print("Folding has already started.")
                        continue

                    # ----- FOLDING TIMESTAMP -----
                    while True:
                        folding_choice = input(
                            "1. Use current date and time\n"
                            "2. Manually enter date and time\n"
                            "Choose here: "
                        ).strip()

                        if folding_choice == "1":
                            parsed_folding_timestamp = datetime.now()

                        elif folding_choice == "2":
                            manual_folding_timestamp = input(
                                "Enter timestamp (dd/mm/yy HH:MM): "
                            )

                            try:
                                parsed_folding_timestamp = datetime.strptime(
                                    manual_folding_timestamp, "%d/%m/%y %H:%M"
                                )

                            except ValueError:
                                print("Invalid date or time.")
                                continue

                        else:
                            print("Press 1 or 2 only.")
                            continue

                        # Reject future timestamps.
                        if parsed_folding_timestamp > datetime.now():
                            print("Timestamp cannot be in the future.")
                            continue

                        # Format the timestamp for SQLite storage.
                        folding_timestamp = parsed_folding_timestamp.strftime(
                            "%Y-%m-%d %H:%M"
                        )

                        # Reject timestamps earlier than receipt.
                        if folding_timestamp < order["received_date"]:
                            print("Folding cannot start before receipt.")
                            continue

                        break

                    # Update the status and folding timestamp.
                    connection.execute(
                        """
                        UPDATE orders
                        SET status = ?, folding_started_at = ?
                        WHERE id = ?
                        """,
                        ("Folding", folding_timestamp, int(order_id))
                    )

                    connection.commit()

                    # Retrieve the updated record.
                    order = connection.execute(
                        "SELECT * FROM orders WHERE id = ?",
                        (int(order_id),)
                    ).fetchone()

                    print("Folding timestamp saved successfully.")
                    display_order(order)


                # ----- ENTER WEIGHT AND PRICE -----
                elif selected_update == "5":

                    # Validate the current status.
                    if order["status"] in (
                        "New", "Waiting for Pickup", "Finished"
                    ):
                        print("Pricing is not available at the current stage.")
                        continue

                    # Map services to timestamp columns.
                    service_columns = {
                        "Washing": "washing_started_at",
                        "Stain removal": "stain_started_at",
                        "Drying": "drying_started_at"
                    }

                    # Identify recorded and missing services.
                    completed_services = []
                    missing_services = []

                    for service in selected_services:
                        if order[service_columns[service]] is None:
                            missing_services.append(service)
                        else:
                            completed_services.append(service)

                    # Require at least one recorded service.
                    if not completed_services:
                        print("No services have been started.")
                        continue

                    # Confirm pricing when selected services are missing.
                    if missing_services:
                        print("Services without recorded timestamps:")
                        print(", ".join(missing_services))

                        confirm = input(
                            "Proceed with pricing anyway? (y/n): "
                        ).strip().lower()

                        if confirm != "y":
                            continue


                    # ----- WEIGHT INPUT -----
                    while True:
                        try:
                            # Convert the input string into a Decimal
                            # for precise weight and price calculations.
                            order_weight = Decimal(
                                input("Enter weight (kg): ").strip().replace(",", ".")
                            )

                            # is_finite() rejects special numerical values
                            # such as Infinity and NaN (Not a Number).
                            # None of these raises InvalidOperation.            
                            # The second condition rejects zero and negative weights.
                            if not order_weight.is_finite() or order_weight <= 0:
                                print("Weight must be a positive number.")
                                continue

                            # Reject weights outside the supported range.
                            if order_weight < Decimal("0.001") or order_weight > 1000:
                                print("Weight must be between 0.001 and 1000 kg.")
                                continue

                            # Exit the input loop after successful validation.
                            break

                        # Handle invalid strings that cannot be converted to Decimal.
                        except InvalidOperation:
                            print("Invalid weight. Please try again.")


                    # ----- PRICE CALCULATION -----
                    laundry_type = order["laundry_type"]
                    suggested_price = None

                    print("===== PRICE CALCULATION =====")
                    print(f"Laundry type: {laundry_type}")
                    print(f"Services: {', '.join(completed_services)}")
                    print(f"Weight: {order_weight} kg")

                    # Special services require manual pricing.
                    if laundry_type == "Stuffed toys":
                        print("Stuffed toys are priced by size.")

                    elif "Stain removal" in completed_services:
                        print("Stain removal requires manual pricing.")
                        print("Minimum charge: 10,000 VND per garment.")

                    # Apply drying-only pricing when Drying is
                    # the only service in the completed_services list.
                    elif completed_services == ["Drying"]:

                        # Calculate the price at 8,000 VND per kg.
                        # max() returns the larger of the two values,
                        # ensuring a minimum charge of 18,000 VND.
                        suggested_price = max(
                            18000, order_weight * 8000
                        )

                        # Display the pricing rules.
                        print("Drying: 8,000 VND/kg")
                        print("Minimum charge: 18,000 VND")

                    # Clothes washing price.
                    elif laundry_type == "Clothes":
                        suggested_price = max(
                            28000, order_weight * 9000
                        )

                        print("Clothes: 9,000 VND/kg")
                        print("Minimum charge: 28,000 VND")

                    # Bedding and curtain price.
                    elif laundry_type in ("Bedding", "Curtain"):
                        suggested_price = order_weight * 18000

                        print(f"{laundry_type}: 18,000 VND/kg")


                    # Round to the nearest 1,000 VND.
                    # Skip rounding when automatic pricing is unavailable.
                    if suggested_price is not None:

                        # Display the original price before rounding.
                        # :, adds thousands separators.
                        # .2f displays two decimal places.
                        print(
                            f"Calculated price: {suggested_price:,.2f} VND"
                        )

                        # Convert the suggested price to Decimal.
                        # quantize() rounds to the specified decimal precision.
                        # 1E3 represents 10 raised to the power of 3 (1,000).
                        # ROUND_HALF_UP rounds halfway values upward.
                        # int() converts the rounded Decimal to an integer
                        # for storage in the SQLite INTEGER column.
                        suggested_price = int(
                            Decimal(suggested_price).quantize(
                                Decimal("1E3"),
                                rounding=ROUND_HALF_UP
                            )
                        )

                        # Display the rounded price with thousands separators.
                        print(
                            f"Suggested price: {suggested_price:,} VND"
                        )


                    # ----- PRICE CONFIRMATION -----
                    # Later in the code has cancel without saving changes.
                    #
                    # if final_price is None:
                    #     continue
                    #
                    # If user cancels pricing, final_price remains None,
                    # Program returns to the update menu without saving anything.
                    final_price = None

                    while True:
                        print("===== PRICE OPTIONS =====")

                        # Display suggested price confirmation
                        # only when automatic pricing is available.
                        if suggested_price is not None:
                            print("1. Confirm suggested price")
                        else:
                            print("1. Suggested price unavailable")

                        print("2. Manually enter price")
                        print("0. Cancel pricing")

                        price_choice = input("Choose here: ").strip()

                        if price_choice == "1":
                            if suggested_price is None:
                                print("No suggested price is available.")
                                continue

                            final_price = suggested_price
                            break

                        elif price_choice == "2":
                            try:
                                # Convert the input string into an integer.
                                manual_price = int(
                                    input("Enter final price (VND): ")
                                )

                                # Reject negative prices.
                                if manual_price < 0:
                                    print("Price cannot be negative.")
                                    continue
                                
                                # Reject excessively large prices.
                                if manual_price > 1000000000:
                                    print("Price cannot exceed 1 billion VND.")
                                    continue
                                
                                # Assign the validated price as the final price.
                                final_price = manual_price
                                
                                # Exit the price confirmation loop.
                                break

                            # Handle input strings that cannot be converted
                            # into an integer.
                            except ValueError:
                                print("Enter a valid whole number.")

                        elif price_choice == "0":
                            break

                        else:
                            print("Invalid choice. Please try again.")

                    # Cancel without saving changes.
                    # Continue is not in this final_price value assign inner loop.
                    # It's in the outer loop, so continue will return to update.
                    if final_price is None:
                        continue

                    # Record the completion timestamp.
                    ready_timestamp = datetime.now().strftime(
                        "%Y-%m-%d %H:%M"
                    )

                    # Save weight, final price, status and completion timestamp.
                    connection.execute(
                        """
                        UPDATE orders
                        SET status = ?,
                            weight_kg = ?,
                            final_price = ?,
                            ready_for_pickup_at = ?
                        WHERE id = ?
                        """,
                        (
                            "Waiting for Pickup",
                            float(order_weight),
                            final_price,
                            ready_timestamp,
                            int(order_id)
                        )
                    )

                    connection.commit()

                    # Retrieve the updated record.
                    order = connection.execute(
                        "SELECT * FROM orders WHERE id = ?",
                        (int(order_id),)
                    ).fetchone()

                    print("Weight and price saved successfully.")
                    print("Order is now waiting for pickup.")

                    display_order(order)


                # ----- CONFIRM PICKUP -----
                elif selected_update == "6":

                    # Prevent duplicate pickup confirmation.
                    if order["picked_up_at"] is not None:
                        print("This order has already been picked up.")
                        continue

                    # Require the order to be ready for pickup.
                    if order["status"] != "Waiting for Pickup":
                        print("This order is not ready for pickup.")
                        continue

                    # ----- PICKUP TIMESTAMP -----
                    while True:
                        pickup_choice = input(
                            "1. Use current date and time\n"
                            "2. Manually enter date and time\n"
                            "Choose here: "
                        ).strip()

                        if pickup_choice == "1":
                            parsed_pickup_timestamp = datetime.now()

                        elif pickup_choice == "2":
                            manual_pickup_timestamp = input(
                                "Enter timestamp (dd/mm/yy HH:MM):"
                            )

                            try:
                                parsed_pickup_timestamp = datetime.strptime(
                                    manual_pickup_timestamp, "%d/%m/%y %H:%M"
                                )

                            except ValueError:
                                print("Invalid date or time.")
                                continue

                        else:
                            print("Press 1 or 2 only.")
                            continue

                        # Reject future timestamps.
                        if parsed_pickup_timestamp > datetime.now():
                            print("Timestamp cannot be in the future.")
                            continue

                        # Format the timestamp for SQLite storage.
                        pickup_timestamp = parsed_pickup_timestamp.strftime(
                            "%Y-%m-%d %H:%M"
                        )

                        # Reject timestamps earlier than order completion.
                        if pickup_timestamp < order["ready_for_pickup_at"]:
                            print("Pickup cannot occur before order completion.")
                            continue

                        break

                    # Update the status and pickup timestamp.
                    connection.execute(
                        """
                        UPDATE orders
                        SET status = ?, picked_up_at = ?
                        WHERE id = ?
                        """,
                        ("Finished", pickup_timestamp, int(order_id))
                    )

                    connection.commit()

                    # Retrieve the updated record.
                    order = connection.execute(
                        "SELECT * FROM orders WHERE id = ?",
                        (int(order_id),)
                    ).fetchone()

                    print("Pickup confirmed successfully.")
                    print("Order is now finished.")
                    display_order(order)



                # ----- ADD OR EDIT NOTES -----
                elif selected_update == "7":

                    # Retrieve and display existing notes.
                    notes = order["notes"]

                    if notes:
                        print(f"Current notes:\n{notes}")
                    else:
                        print("No existing notes.")

                    while True:
                        print("===== NOTE OPTIONS =====")
                        print("1. Add new notes")
                        print("2. Replace existing notes")
                        print("3. Delete all notes")
                        print("0. Cancel")

                        note_choice = input("Choose here: ").strip()

                        if note_choice == "1":
                            new_note = input("Enter new notes: ").strip()

                            # Reject empty notes.
                            if not new_note:
                                print("Notes cannot be empty.")
                                continue

                            # Append new notes on a separate line
                            # without removing existing notes.
                            if notes:
                                notes = notes + "\n" + new_note
                            else:
                                notes = new_note

                            break

                        elif note_choice == "2":
                            new_note = input(
                                "Enter replacement notes: "
                            ).strip()

                            # Reject empty replacement notes.
                            if not new_note:
                                print("Notes cannot be empty.")
                                continue

                            # Replace all existing notes.
                            notes = new_note
                            break

                        elif note_choice == "3":
                            confirm = input(
                                "Delete all existing notes? (y/n): "
                            ).strip().lower()

                            if confirm != "y":
                                continue

                            # Python None represents NULL in SQLite.
                            notes = None
                            break

                        elif note_choice == "0":
                            break

                        else:
                            print("Invalid choice. Please try again.")

                    # Cancel without saving changes.
                    if note_choice == "0":
                        continue

                    # Update only the notes column of the selected order.
                    connection.execute(
                        """
                        UPDATE orders
                        SET notes = ?
                        WHERE id = ?
                        """,
                        (notes, int(order_id))
                    )

                    connection.commit()

                    # Retrieve the updated record.
                    order = connection.execute(
                        "SELECT * FROM orders WHERE id = ?",
                        (int(order_id),)
                    ).fetchone()

                    print("Notes updated successfully.")
                    display_order(order)

                # ----- SELECT ANOTHER ORDER -----
                elif selected_update == "8":

                    # Exit the update menu loop and return
                    # to the order ID selection loop.
                    break

                # ----- RETURN TO MAIN MENU -----
                elif selected_update == "0":

                    # Exit option3() entirely.
                    return

    finally:
        # Close the database connection when the try block exits,
        # including normal returns and unhandled exceptions.
        connection.close()


def option4():
    # This prints the goodbye message; show_menu() stops its own loop.
    print("===== EXIT =====")
    print("Thank you for using the Laundry Management System!")
    print("Goodbye!")


# Start the application only when this file is executed directly.
if __name__ == "__main__":
    initialize_database()
    show_menu()