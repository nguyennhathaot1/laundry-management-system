# ============================================================
# LAUNDRY MANAGEMENT SYSTEM
# Version: Early CLI prototype
#
# CURRENT FEATURES:
# - Interactive menu with options 1-5
# - Create multiple orders during one program session
# - Validate received date/time and expected pickup date
# - Allow past received dates after user confirmation
# - Choose an expected pickup period
# - Store orders temporarily as dictionaries in a list
# - Display a summary when a new order is created
#
# NEXT STEPS (rough order, not all at once):
# TODO 1: Show saved orders in Option 2 (learn for loops/dictionaries).
# TODO 2: Validate empty customer names and laundry types.
# TODO 3: Add a simple order ID; implement updates and searching.
# TODO 4: Save/load orders with SQLite instead of memory only.
# TODO 5: Add laundry statuses and day-based views.
# TODO 6: Later, add pricing, completion dates, and payment tracking.
# ============================================================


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
# WARNING: All orders disappear when the program closes.
orders = []


def new_order():
    # TODO: Reject empty/whitespace-only customer names and laundry types.
    customer_name = input("Enter customer name: ")
    laundry_type = input("Enter laundry type: ")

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

            # Exit the OUTER loop if date is today/future, or past date was
            # accepted with "n". We don't need an else for this shared exit.
            break

        except ValueError:
            # The date/time could not be parsed, so the OUTER loop repeats.
            print("Invalid date or time. Please try again.")

    # strftime() formats the accepted datetime object as a storage string.
    # Keep date + exact received time together (YYYY-MM-DD HH:MM).
    storage_received_date = parsed_received_date.strftime("%Y-%m-%d %H:%M")

    # TODO: Decide how to handle received dates in the future.
    # Right now, a future received date is accepted without warning.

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
        expected_pickup_time = input(
            "Enter expected pickup time (morning/noon/afternoon/evening): "
        )

        # strip() removes surrounding spaces; lower() ignores capitalization.
        if expected_pickup_time.strip().lower() in (
            "morning", "noon", "afternoon", "evening"
        ):
            expected_pickup_time = expected_pickup_time.strip().lower()
            break
        else:
            print(
                "Please type in the correct pickup time format as 'morning', 'noon', 'afternoon' or 'evening'"
            )

    # ----- STORE THE ORDER -----
    # A dictionary contains key:value pairs.
    # Example: "Customer name" is a key; customer_name supplies its value.
    # Store pickup date and pickup period separately for easier filtering later.
    order = {
        "Customer name": customer_name,
        "Laundry type": laundry_type,
        "Received date": storage_received_date,
        "Expected pickup date": storage_expected_pickup_date,
        "Expected pickup period": expected_pickup_time
    }

    # Append the new dictionary to the END of the global orders list.
    # orders[0] gets the first order; orders[1] gets the second, etc.
    # orders[0]["Customer name"] gets a value from the first dictionary.
    orders.append(order)

    # TODO: Give each order a unique ID before implementing update/search.
    # TODO: Later, save orders in SQLite so they persist after restarting.

    # Display may combine fields even when storage keeps them separate.
    print("===== ORDER SUMMARY =====")
    print(f"Customer name: {customer_name}")
    print(f"Laundry type: {laundry_type}")
    print(f"Received date: {storage_received_date}")
    print(
        f"Expected pickup date: {storage_expected_pickup_date} - {expected_pickup_time.title()}"
    )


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

                # TODO: Consider an error message for other inputs here.

        else:
            print("Invalid choice, please try again!")


def option2():
    # TODO (NEXT): Display the dictionaries already stored in orders.
    # TODO: Show a clear message when orders is empty.
    # TODO: Learn for loops, then use one to display orders one by one.
    print("===== VIEW ORDERS =====")
    print("Welcome to the View Orders screen!")

    while True:
        enter = input("Press Enter to return...")

        if enter == "":
            break  # Return to show_menu() after the function finishes.
        else:
            print("Invalid choice, please try again!")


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
