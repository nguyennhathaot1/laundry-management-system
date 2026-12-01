# ============================================================
# LAUNDRY MANAGEMENT SYSTEM
# Version: Early CLI prototype
#
# CURRENT FEATURES:
# - Interactive menu with options 1-5
# - Create multiple orders during one program session
# - Reject empty customer names; validate laundry types and service selections
# - Reject duplicate services and translate selection codes into names
# - Validate received date/time and expected pickup date
# - Confirm past or future received dates before accepting them
# - Choose an expected pickup period
# - Keep current-session orders as dictionaries in a list
# - Display a summary when a new order is created
# - View saved SQLite orders, including after restarting Python
# - Save newly created orders to SQLite
#
# NEXT STEPS (rough order, not all at once):
# TODO 1: Use SQLite's existing order IDs to implement updates and searching.
# TODO 2: Add laundry statuses and day-based views.
# TODO 3: Later, add pricing, completion dates, and payment tracking.
# ============================================================

import sqlite3
from datetime import datetime


def show_menu():
    # This list stores references to functions, not the results of calling them.
    # Index 0 is a placeholder so options 1-5 match indexes 1-5.
    options = ["Try again", option1, option2, option3, option4, option5]

    # Keep showing the main menu until the user selects option 5.
    while True:
        print("")
        print("Welcome to the Laundry Shop!")
        print("===== LAUNDRY MANAGEMENT SYSTEM =====")
        print("1. Add New Orders")
        print("2. View Orders")
        print("3. Update Orders")
        print("4. Search Orders")
        print("5. Exit")
        print("Select an option: ", end="")

        number = input("Type number 1-5 to choose an option: ")

        if number in ("1", "2", "3", "4"):
            # input() returns a string. Convert it to an integer for list indexing.
            # The parentheses at the end call the selected function.
            options[int(number)]()

        elif number == "5":
            options[int(number)]()  # Call option5() to print the goodbye message.
            break                   # Exit this menu loop and end the program.

        else:
            print("Invalid choice, please try again")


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

            # Future received dates also require employee confirmation.
            elif parsed_received_date.date() > today:
                while True:
                    received_date_step2 = input(
                        "Received date is set in the future, do you want to try again? (y/n): "
                    ).strip().lower()

                    if received_date_step2 in ("y", "n"):
                        break  # Exit INNER confirmation loop only.

                    # An invalid answer repeats the INNER loop, not date input.
                    print("Invalid input, press only 'y' or 'n' to proceed!")

                if received_date_step2 == "y":
                    # The inner loop has ended. This continue affects the
                    # OUTER received-date loop, asking for a different date.
                    continue
            # Reaching here means: today's date, or a past/future date
            # explicitly accepted with "n". Exit the received-date loop.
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

    # ----- STORE THE ORDER -----
    # A dictionary contains key:value pairs.
    # Example: "Customer name" is a key; storage_customer_name is its value.
    # Store pickup date and pickup period separately for easier filtering later.
    order = {
        "Customer name": storage_customer_name,
        "Laundry type": selected_type,
        "Laundry services": selected_services,
        "Received date": storage_received_date,
        "Expected pickup date": storage_expected_pickup_date,
        "Expected pickup period": expected_pickup_period
    }

    # Convert the services list into text ONLY for SQLite storage.
    # Keep the list itself in the Python order dictionary.
    services_text = ", ".join(order["Laundry services"])

    # Connect to the existing database (table created earlier in test.py).
    connection = sqlite3.connect("laundry_orders.db")

    connection.execute(
        """
        INSERT INTO orders (
                            customer_name,
                            laundry_type,
                            laundry_services,
                            received_date,
                            expected_pickup_date,
                            expected_pickup_period
                            )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            order["Customer name"],
            order["Laundry type"],
            services_text,
            order["Received date"],
            order["Expected pickup date"],
            order["Expected pickup period"]
        )
    )

    connection.commit()

    connection.close()

    # Only add the order to this session's list after the database save succeeds.
    # orders[0] gets the first order; orders[1] gets the second, etc.
    orders.append(order)

    # SQLite already assigns a unique ID to each saved order.
    # Later, use that ID to select an order for updates or searching.

    # Display the newly created order.
    print("===== ORDER SUMMARY =====")
    print(f"Customer name: {storage_customer_name}")
    # join() formats the service list for display; the stored list stays unchanged.
    print(f"Laundry type: {selected_type}")
    print(f"Laundry services: {services_text}")
    print(f"Received date: {storage_received_date}")
    print(f"Expected pickup date: {storage_expected_pickup_date}")
    print(f"Expected pickup period: {expected_pickup_period}")


def option1():
    # Interface for creating one or more orders.
    print("")
    print("===== ADD NEW ORDER =====")
    print("Welcome to the Add New Order screen!")

    # OUTER loop: ask whether to create an order or return to the menu.
    while True:
        option1_next = input("Press 1 to add new order, 2 to return to menu. ")

        if option1_next == "1":
            new_order()

            # INNER loop: allow additional orders after the first.
            while True:
                option1_next = input("Press 1 to add more order, 2 to return to menu. ")

                if option1_next == "1":
                    new_order()

                elif option1_next == "2":
                    # return exits option1() entirely, not just this loop.
                    # Execution resumes in show_menu(), which called option1().
                    return

                else:
                    print("Try again.")

        elif option1_next == "2":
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




def option2():
    # Display orders saved in the SQLite database.
    # Unlike the old 'orders = []' list, database records
    # remain saved even after closing and restarting Python.

    print("===== VIEW ORDERS =====")
    print("Welcome to the View Orders screen!")

    # Keep displaying the View Orders menu until:
    # - The employee chooses 2 to return to the main menu.
    # - The employee finishes viewing orders and presses Enter.
    while True:
        view_orders_choice = input(
            "Press 1 to show orders, 2 to return to menu: "
        )

        if view_orders_choice == "1":

            # Open a connection to the SQLite database file.
            connection = sqlite3.connect("laundry_orders.db")

            # execute() sends the SQL statement to SQLite.
            # SELECT * FROM orders retrieves all columns
            # from every row in the orders table.
            #
            # fetchall() returns a list of tuples.
            # Each tuple represents one saved order.
            #
            # Example:
            # saved_orders = [
            #     (1, "An", "Clothes", "Washing", ...),
            #     (2, "Binh", "Bedding", "Drying", ...)
            # ]
            saved_orders = connection.execute(
                "SELECT * FROM orders"
            ).fetchall()

            # Close the connection after retrieving the data.
            # This does not delete the database or its records.
            # saved_orders can still be used after closing.
            connection.close()

            # Retrieve the orders each time the employee chooses 1.
            # This ensures the query uses the current database data,
            # even if the database has changed since entering option2().

            # If the query returns no records, saved_orders is [].
            # An empty list is falsy, so 'not saved_orders' is True.
            if not saved_orders:
                input(
                    "No orders found. "
                    "Press Enter to return to View Orders."
                )

                # Restart the current while loop.
                # Return to the View Orders menu, not the main menu.
                continue

            # Each iteration assigns one order tuple to 'order'.
            # Access its values using their column indexes:
            #
            # order[0] = Order ID
            # order[1] = Customer name
            # order[2] = Laundry type
            # order[3] = Laundry services
            # order[4] = Received date
            # order[5] = Expected pickup date
            # order[6] = Expected pickup period

            for order in saved_orders:
                print(f"===== ORDER #{order[0]} =====")
                print(f"Customer name: {order[1]}")
                print(f"Laundry type: {order[2]}")
                print(f"Laundry services: {order[3]}")
                print(f"Received date: {order[4]}")
                print(f"Expected pickup date: {order[5]}")
                print(f"Expected pickup period: {order[6]}")
                print("-" * 40)

            # After the for loop finishes, execution continues
            # to the input() at the end of the while loop.

        elif view_orders_choice == "2":
            # Exit the while loop immediately.
            # Since nothing follows the loop in option2(),
            # the function finishes and returns to show_menu().
            break

        else:
            # Invalid input: print an error and restart
            # the View Orders menu instead of returning
            # to the main menu by using continue.
            print("Invalid input, try again.")
            continue

        # This part is reached after displaying all orders.
        # input() pauses execution until Enter is pressed.
        # Then break exits the while loop, ending option2().
        input("Press Enter to return to the main menu...")
        break


def option3():
    # TODO: Show/select an existing order, ideally by unique order ID.
    # TODO: Let the user change allowed fields and revalidate dates.
    print("===== UPDATE ORDER =====")
    print("Welcome to the Update Order screen!")

    while True:
        enter = input("Press Enter to return...")

        if enter == "":
            break
        else:
            print("Invalid choice, please try again!")


def option4():
    # TODO: Search orders by customer name and/or order ID.
    # TODO: Later, filter by pickup date and pickup period.
    print("===== SEARCH ORDERS =====")
    print("Welcome to the Search Orders screen!")

    while True:
        enter = input("Press Enter to return...")

        if enter == "":
            break
        else:
            print("Invalid choice, please try again!")


def option5():
    # This prints the goodbye message; show_menu() stops its own loop.
    print("===== EXIT =====")
    print("Thank you for using the Laundry Management System!")
    print("Goodbye!")


# TODO (later): Learn the "if __name__ == '__main__'" convention.
# For now, start the menu after all the functions are defined.
show_menu()
