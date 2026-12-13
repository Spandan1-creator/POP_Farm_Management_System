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

print("\nYou selected option:", choice)

choice = input("\nEnter your choice (1-7): ")

if choice == '1':
    print("\nYou selected option 1: Add Crop")
    # Code to add crop goes here

elif choice == '2':
    print("\nYou selected option 2: View Crops")
    # Code to view crops goes here

elif choice == '3':
    print("\nYou selected option 3: Add Livestock")
    # Code to add livestock goes here

elif choice == '4':
    print("\nYou selected option 4: View Livestock")
    # Code to view livestock goes here

elif choice == '5':
    print("\nYou selected option 5: Manage Inventory")
    # Code to manage inventory goes here

elif choice == '6':
    print("\nYou selected option 6: View Dashboard")
    # Code to view dashboard goes here

elif choice == '7':
    print("\nYou selected option 7: Exit")
    # Code to exit the application goes here

else:
    print("\nInvalid choice!")


while True:
    print("Farm Management System ")

    choice = input("Enter your choice (1-7): ")

    if choice == "7":
        print("Exiting the application...")
        break