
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

# CREATING LIST
crops = []


# CROP FUNCTION ADDED
def add_crop():

    print("\nAdd Crop")

    name = input("Enter crop name: ")
    category = input("Enter crop category: ")
    area = float(input("Enter crop area (in acres): "))

    crop = Crop(name, category, area)

    crops.append(crop)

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
        print("Livestock management coming soon!")

    elif choice == '4':
        print("Livestock viewing coming soon!")

    elif choice == '5':
        print("Inventory management coming soon!")

    elif choice == '6':
        print("Dashboard coming soon!")

    elif choice == '7':
        print("Thank you for using Farm Management System")

    else:
        print("\nInvalid choice!")
