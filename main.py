
import json
from pathlib import Path


FILE_NAME = "farm_data.json"

CROP_CATEGORIES = ["Cereal", "Vegetable", "Fruit", "Other"]

# CREATING CROP CLASS
class Crop:
    def __init__(self, name, category, area):
        self.name = name
        self.category = category
        self.area = area

    def display_info(self):
        print(f"Crop Name: {self.name}")
        print(f"Category: {self.category}")
        print(f"Area: {self.area} acres")



# CREATING LIVESTOK CLASS
class Livestock:
    def __init__(self, animal_type, quantity):
        self.animal_type = animal_type
        self.quantity = quantity

    def display_info(self):
        print(f"Livestock Type: {self.animal_type}")
        print(f"Quantity: {self.quantity}")
        print(f"Quantity: {self.quantity}")


# DATA STRUCTURES

crops = []
crop_names = set()

livestock = []

inventory = {}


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
        "inventory": inventory
    }

    try:
        with open(FILE_NAME, "w") as f:
            json.dump(data, f)

        print("Data saved successfully!")

    except OSError:
        print("Error saving data: ")


# LOAD DATA FUNCTION

def load_data():

    global crops, crop_names, livestock, inventory

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        crops = []
        crop_names = set()
        livestock = []
        inventory = data.get("inventory", {})

        for item in data.get("crops", []):

            crop = Crop(
                item["name"],
                item["category"],
                item["area"]
            )
            crops.append(crop)
            crop_names.add(item["name"].lower())

        for item in data.get("livestock", []):
            animal = Livestock(
                item["animal_type"],
                item["quantity"]
            )

            livestock.append(animal)

        print("Data loaded successfully!")

    except FileNotFoundError:
        print("Data file not found. Starting with empty data.")

    except json.JSONDecodeError:
        print("Error decoding JSON data. Starting with empty data.")


# CROP FUNCTION ADDED
def add_crop():

    print("\nAdd Crop")

    name = input("Enter crop name: ")

    if name.lower() in crop_names:
        print("Crop with this name already exists!")
        return

    category = input("Enter crop category: ")
    area = float(input("Enter crop area (in acres): "))

    crop = Crop(name, category, area)
    

    crops.append(crop)
    crop_names.add(name.lower())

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


# DASHBOARD

def view_dashboard():

    print("\n--- FARM DASHBOARD ---")

    total_animals = sum(
        animal.quantity for animal in livestock
    )

    print("Total Crop Records:", len(crops))
    print("Total Livestock Records:", len(livestock))
    print("Total Animals:", total_animals)
    print("Total Inventory Items:", len(inventory))


#LOAD SAVED DATA 

load_data()

# MAIN MENU

while True:

    print("==================================")
    print("     FARM MANAGEMENT SYSTEM")
    print("==================================")
    print("Welcome to the application!!")

    print("\n1. Add Crop")
    print("2. View Crops")
    print("3. Add Livestock")
    print("4. View Livestock")
    print("5. Manage Inventory")
    print("6. View Dashboard")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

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
        view_dashboard()

    elif choice == '7':
        print("Thank you for using Farm Management System!!")
        break 

    else:
        print("\nInvalid choice!")
