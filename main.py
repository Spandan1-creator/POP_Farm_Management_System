import os
import json
from pathlib import Path


FILE_NAME = "farm_data.json"

CROP_CATEGORIES = ["Cereal", "Vegetable", "Fruit", "Other"]

# CROP CLASS
class Crop:
    def __init__(self, name, category, area):
        self.name = name
        self.category = category
        self.area = area

    def display_info(self):
        print(f"Crop Name: {self.name}")
        print(f"Category: {self.category}")
        print(f"Area: {self.area} acres")



# LIVESTOK CLASS
class Livestock:
    def __init__(self, animal_type, quantity):
        self.animal_type = animal_type
        self.quantity = quantity

    def display_info(self):
        print(f"Livestock Type: {self.animal_type}")
        print(f"Quantity: {self.quantity}")
        print(f"Quantity: {self.quantity}")


#SALE CLASS
class Sale:

    def __init__(self, product, quantity, price):
        self.product = product
        self.quantity = quantity
        self.price = price
        self.total = quantity * price

    def display_info(self):
        print("Product:", self.product)
        print("Quantity:", self.quantity)
        print("Price per unit: Rs.", self.price)
        print("Total: Rs.", self.total)



# DATA STRUCTURES

crops = []
crop_names = set()

livestock = []

inventory = {}

sales = []


# SAVE DATA FUNCTION

def save_data():
    data = {
        "crops": [
            {
                "name": crop.name,
                "category": crop.category,
                "area": crop.area
            }
            for crop in crops
        ],

        "livestock": [
            {
                "animal_type": animal.animal_type,
                "quantity": animal.quantity
            }
            for animal in livestock
        ],

        "inventory": inventory,
        
        "sales": [
                    {
                        "product": sale.product,
                        "quantity": sale.quantity,
                        "price": sale.price
                    }
                    for sale in sales
                ],
    }

    try:
        with open(FILE_NAME, "w") as f:
            json.dump(data, f)

        print("Data saved successfully!")

    except OSError:
        print("Error saving data: ")


# LOAD DATA FUNCTION

def load_data():

    global crops, crop_names, livestock, inventory, sales

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        # CHECK MAIN DATA STRUCTURE
        if not isinstance(data, dict):
            raise ValueError("Invalid data format")

        # LOAD CROPS
        loaded_crops = []
        loaded_names = set()

        for item in data.get("crops", []):
            crop = Crop(
                item["name"],
                item["category"],
                item["area"]
            )
            loaded_crops.append(crop)
            loaded_names.add(crop.name.lower())

        # LOAD LIVESTOCK
        loaded_livestock = []

        for item in data.get("livestock", []):
            animal = Livestock(
                item["animal_type"],
                item["quantity"]
            )
            loaded_livestock.append(animal)

        # LOAD SALES
        loaded_sales = []

        for item in data.get("sales", []):
            sale = Sale(
                item["product"],
                item["quantity"],
                item["price"]
            )
            loaded_sales.append(sale)

        crops = loaded_crops
        crop_names = loaded_names
        livestock = loaded_livestock
        sales = loaded_sales
        inventory = data.get("inventory", {})

        print("Data loaded successfully!")

    except FileNotFoundError:
        print("Data file not found. Starting with empty data.")

    except json.JSONDecodeError:
        print("Error decoding JSON data. Starting with empty data.")


# CROP FUNCTION ADDED
def add_crop():

    print("\nAdd Crop")

    name = input("Enter crop name: ")

    if not name:
            print("Crop name cannot be empty!")
            return
    
    if name.lower() in crop_names:
        print("Crop with this name already exists!")
        return

    category = input("Enter crop category: ").strip().title()

    if category not in CROP_CATEGORIES:
        print("Invalid crop category!")
        return

    try:
        area = float(input("Enter crop area (in acres): "))

        if area <=0:
            print("Area must be gerater than zero!")
            return

    except ValueError:
        print("Invalid area! Enter a number")
        return
    
    crop = Crop(name, category, area)
    

    crops.append(crop)
    crop_names.add(name.lower())

    save_data()

    print("\nCrop added successfully!")


#VIEWING CROP FUNCTION
def view_crops():

    print("\n---VIEW CROPS---")

    if not crops:
        print("No crops found!")

    else:
        for crop in crops:
            crop.display_info()
            print("--------------------")

# ADDING LIVESTOCK

def add_livestock():
    print("\n---- ADD LIVESTOCK ----")

    animal_type = input("Enter animal type:").strip()

    if not animal_type:
        print("Animal type cannot be empty!")
        return

    try:
        quantity = int(input("Enter quantity:"))

        if quantity <=0:
            print("Quantity must be greater than zero!")
            return

    except ValueError:
        print("Invalid quantity1")
        return

    animal = Livestock(animal_type, quantity)

    livestock.append(animal)

    save_data()
    print("\nLivestock added successfully!")

# VIEWING LIVESTOCK

def view_livestock():
    print("\n---VIEW LIVESTOCK---")

    if not livestock:
        print("No livestock found!")

    else:
        for animal in livestock:
            animal.display_info()
            print("--------------------")


#MANAGING INVENTORY

def manage_inventory():
    print("\n---MANAGE INVENTORY---")

    item = input("Enter item name: ").strip().title()

    if not item:
        print("Item name cannot be empty!")
        return

    try:
        quantity = int(input("Enter quantity:"))

        if quantity <= 0:
            print("Quantity must be greater than zero")
            return

    except ValueError:
        print("Invalid quantity!")
        return 
    
    if item in inventory:
        inventory[item] += quantity
    else:
        inventory[item] = quantity

        print("Inventory updated successfully!")


# VIEWING INVENTORY

def view_inventory():
    print("\n---VIEW INVENTORY---")

    if not inventory:
        print("No inventory found!")

    else:
        for item, quantity in inventory.items():
            print(item, ":", quantity)


def add_sale():
    print("\n --- ADD SALE ---")

    product = input("Enter product name:")

    if not product:
        print("Item name cannot be empty!")
        return

    try:
        quantity = float(input("Enter quantities sold:"))
        price = float(input("Enter price per unit:"))

        if quantity<= 0 or price<= 0:
            print("Quantity and price must be greater than zero!")
            return
        
    except ValueError:
        print("Invalid input! Enter numbers only.")
        return

    sale = Sale(product, quantity, price)

    sales.append(sale)

    save_data()

    print("Sales recorded successfully!")
    print(f"Total Amount: Rs.{sale.total}")


def view_sales():
    print("\n---VIEW SALES---")

    if not sales:
        print("No sales records found!")

    else:
        for sale in sales:
            sale.display_info()
            print("---------------")


# DASHBOARD

def view_dashboard():

    total_animals = sum(
        animal.quantity for animal in livestock
    )

    total_revenue = sum(
        sale.total for sale in sales
    )

    print("\n" + "=" * 45)
    print("         FARM DASHBOARD")
    print("=" * 45)

    print("\n FARM STATISCTICS")
    print("- * 45")

    print("Total Crop Records:  ", len(crops))
    print("Total Livestock Records: ", len(livestock))
    print("Total Animals:   ", total_animals)
    print("Total Inventory Items:   ", len(inventory))
    print("Total Sales Records: ", len(sales))
    print("Total Revenue:   Rs.", total_revenue)

    print("\n  FINANCIAL SUMMARY")
    print("-" * 45)

    print(f"  Total Revenue            : Rs. {total_revenue:,.2f}")

    print("=" * 45)

#DISPLAY FUNCTIONS

def clear_screen():
    os.system("cls")

def show_header():

    print("=" * 45)
    print("      FARM MANAGEMENT SYSTEM")
    print("      Smart Farming Made Simple")
    print("=" * 45)

def show_menu():

    print("==================================")
    print("     FARM MANAGEMENT SYSTEM")
    print("==================================")
    print("Welcome to the application!!")
    
    print("\n-------------MAIN MENU-------------")

    print("\n FARM MANAGEMENT")
    print("\n1. Add Crop")
    print("2. View Crops")
    print("3. Add Livestock")
    print("4. View Livestock")

    print("\n INVENTORY & SALES")
    print("5. Manage Inventory")
    print("6. View Inventory")
    print("7. Add Sales")
    print("8. View Sales")

    print("\n REPORTS")
    print("9. View Dashboard")

    print("\n 10. Exit")

    print("-" * 45)
    

#LOAD SAVED DATA 

load_data()

#MAIN MENU

while True:

    clear_screen()

    show_header()
    show_menu
    

    choice = input("\nEnter your choice (1-10): ").strip()

    if choice == '1':
        add_crop()

    elif choice == '2':
        view_crops()

    elif choice == '3':
        add_livestock()

    elif choice == '4':
        view_livestock()

    elif choice == '5':
        manage_inventory()

    elif choice == '6':
        view_inventory()

    elif choice == '7':
        add_sale()

    elif choice == '8':
            view_sales()

    elif choice == '9':
        view_dashboard()

    elif choice == '10':
        print("Thank you for using Farm Management System!!")

        save_data()
        break 

    else:
        print("\nInvalid choice!")

    print("\n Press Enter to return to main menu...")
