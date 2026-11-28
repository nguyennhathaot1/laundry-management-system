def show_menu():
    print("Welcome to the Laundry Shop!")
    print("===== LAUNDRY MANAGEMENT SYSTEM =====")
    print("1. Add New Orders")
    print("2. View Orders")
    print("3. Update Orders")
    print("4. Search Orders")
    print("5. Exit")
    print("Select an option: ", end="")
    options = ["Try again",option1,option2,option3,option4,option5]
    while True:
        number = input("Type number 1-5 to choose an option: ")
        if number in ("1", "2", "3", "4"):
            options[int(number)]()
        elif number == "5":
            options[int(number)]()
            break
        else:
            print("Invalid choice, please try again")

def option1():
    print("===== ADD NEW ORDER =====")
    print("Welcome to the Add New Order screen!")
    print("Press Enter to return")
    while True:
        enter = input()
        if enter == "":
            break
        print("Invalid choice, please try again!")

def option2():
    print("===== VIEW ORDERS =====")
    print("Welcome to the View Orders screen!")
    enter = input("Press Enter to return...")
    while True:
        enter = input()
        if enter == "":
            break
        print("Invalid choice, please try again!")

def option3():
    print("===== UPDATE ORDER =====")
    print("Welcome to the Update Order screen!")
    enter = input("Press Enter to return...")
    while True:
        enter = input()
        if enter == "":
            break
        print("Invalid choice, please try again!")
    
def option4():
    print("===== SEARCH ORDERS =====")
    print("Welcome to the Search Orders screen!")
    enter = input("Press Enter to return...")
    while True:
        enter = input()
        if enter == "":
            break
        print("Invalid choice, please try again!")
    
def option5():
    print("===== EXIT =====")
    print("Thank you for using the Laundry Management System!")
    print("Goodbye!")

show_menu()