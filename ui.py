
# UI FUNCTIONS

def show_header():

    print("\n" + "=" * 50)
    print("         FARM MANAGEMENT SYSTEM")
    print("         Smart Farming Made Simple")
    print("=" * 50)

def show_menu():
    
    print("\n-------------MAIN MENU-------------")

    print("\n FARM MANAGEMENT")
    print("\n1. Add Crop")
    print("2. View Crops")
    print("3. Add Livestock")
    print("4. View Livestock")
    print("5. Search Crops")


    print("\n INVENTORY & SALES")
    print("6. Manage Inventory")
    print("7. View Inventory")
    print("8. Add Sales")
    print("9. View Sales")

    print("\n REPORTS")
    print("10. View Dashboard")

    print("0. Exit")

    print("=" * 50)


def show_section(title):
    
    print("\n" + "=" * 50)
    print(f" {title.upper()}")
    print("=" * 50)

def success_message(message):

    print("\n[SUCCESS] "+ message)


def error_message(message):

    print("\n[ERROR] "+ message)

def pause():
    input("\nPress Enter to return to main menu...")

def get_non_empty(prompt):

    while True:

        value = input(prompt).strip()

        if value :
            return value

        error_message("This field cannot be empty! ")


def get_positive_float(prompt):

     while True:
         
        try:
             value = float(input(prompt))

             if value > 0:
                 return value

             error_message("Enter a number greater than zero! ")

        except ValueError:

            error_message("Please enter a valid number! ")


def get_positive_integer(prompt):

     while True:
         
        try:
             value = int(input(prompt))

             if value > 0:
                 return value

             error_message("Enter a number greater than zero! ")

        except ValueError:

            error_message("Please enter a valid whole number! ")


def show_table(headers, row):

    if not row:
        print("No records found!")
        return

    print("\n" + "-" * 45)

    # Display headings

    for header in headers:
        print(f"{header:<15}", end="")

    print()

    print("-" * 45)

    # Dispaly records
    
    for row in row:
        for value in row:
            print(f"{str(value):<15}", end="")

        print()
        
    print("-" * 45)
        