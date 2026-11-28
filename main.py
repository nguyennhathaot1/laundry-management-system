# ============================================================
# LAUNDRY MANAGEMENT SYSTEM
# Version: Early CLI prototype
#
# Features:
# - Interactive main menu
# - Input validation
# - Create multiple laundry orders
# - Store orders temporarily in memory
#
# TODO:
# - Display stored orders
# - Update and search orders
# - Save orders permanently using SQLite
# ============================================================


def show_menu():
    # Store option functions references in a list.
    # Index 0 is a placeholder so option numbers match list indices.
    options = ["Try again", option1, option2, option3, option4, option5]

    # Keep displaying the main menu until the user chooses Exit with while True.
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
            # Convert the input string into an integer.
            # Retrieve and call the corresponding option function.
            options[int(number)]()

        elif number == "5":
            # Display the goodbye message in option 5, then exit the main loop.
            options[int(number)]()
            break

        else:
            # Reject invalid input without crashing the program.
            print("Invalid choice, please try again")


# Global list containing all orders created during this session.
# Each order is stored as a dictionary, created through new_order().
# WARNING: For now, this data disappears when the program closes.
orders = []


def new_order():
    # Collect order information from the user.
    customer_name = input("Enter customer name. ")
    laundry_type = input("Enter laundry type. ")
    received_date = input("Enter received date. ")
    expected_pickup = input("Enter expected pickup. ")

    # Group the collected information into one order dictionary.
    # Keys identify each field; values come from user input.
    order = {
        "Customer name": customer_name,
        "Laundry type": laundry_type,
        "Received date": received_date,
        "Expected pickup": expected_pickup
    }

    # Each call to new_order() creates a new dictionary using the user's inputs.
    # orders.append(order) adds that dictionary to the END of the orders list.
    # The first order is stored at index 0, the second at index 1, and so on.
    # To access specific information:
    # orders[0]["Customer name"] -> First order's customer name
    # orders[1]["Laundry type"]  -> Second order's laundry type
    orders.append(order)

    # Display a summary of the newly created order.
    print("===== ORDER SUMMARY =====")
    print(f"Customer name: {customer_name}")
    print(f"Laundry type: {laundry_type}")
    print(f"Received date: {received_date}")
    print(f"Expected pickup: {expected_pickup}")


def option1():
    # Interface for creating new laundry orders.
    print("")
    print("===== ADD NEW ORDER =====")
    print("Welcome to the Add New Order screen!")

    # Outer loop: wait for the user's initial choice.
    while True:
        option1_next = input("Press 1 to add new order, 2 to return to menu. ")

        if option1_next == "1":
            new_order()

            # Inner loop: allow multiple orders in one session.
            while True:
                option1_next = input("Press 1 to add more order, 2 to return to menu. ")

                if option1_next == "1":
                    new_order()

                elif option1_next == "2":
                    # return exits option1() completely,
                    # including both nested loops.
                    # Control flow goes back to show_menu().
                    return

                else:
                    print("Try again.")

        elif option1_next == "2":
            # Allow the user to confirm returning to the main menu
            # or cancel and return to the previous selection.
            while True:
                enter = input("Enter to return to menu, else pressed 0 to go back. ")

                if enter == "":
                    # Exit option1() and return to show_menu().
                    return

                elif enter == "0":
                    # break exits ONLY this inner loop.
                    # The outer loop then asks for a choice again.
                    break

        else:
            print("Invalid choice, please try again!")


def option2():
    # TODO: Display all dictionaries stored in orders.
    print("===== VIEW ORDERS =====")
    print("Welcome to the View Orders screen!")

    while True:
        enter = input("Press Enter to return...")

        if enter == "":
            break 

        else:
            print("Invalid choice, please try again!")


def option3():
    # TODO: Allow the user to select and modify an existing order.
    print("===== UPDATE ORDER =====")
    print("Welcome to the Update Order screen!")

    while True:
        enter = input("Press Enter to return...")

        if enter == "":
            break

        else:
            print("Invalid choice, please try again!")


def option4():
    # TODO: Search stored orders using customer or order information.
    print("===== SEARCH ORDERS =====")
    print("Welcome to the Search Orders screen!")

    while True:
        enter = input("Press Enter to return...")

        if enter == "":
            break

        else:
            print("Invalid choice, please try again!")


def option5():
    # Display the exit message.
    # show_menu() is responsible for stopping the main loop.
    print("===== EXIT =====")
    print("Thank you for using the Laundry Management System!")
    print("Goodbye!")


# Program entry point.
# Start the main menu after all functions have been defined.
show_menu()
