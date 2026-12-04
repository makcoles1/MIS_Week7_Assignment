# Problem 2

inventory = {}
choice = 0

while choice != 7:
    print("\nCAMPUS TECHNOLOGY INVENTORY")
    print("1. Look up equipment")
    print("2. Add new equipment")
    print("3. Change equipment quantity")
    print("4. Delete equipment")
    print("5. Display complete inventory")
    print("6. Display reorder report")
    print("7. Quit")

    choice = int(input("Enter your choice (1-7): "))

    if choice == 1:
        name = input("Enter equipment name: ")
        if name in inventory:
            print("Quantity:", inventory[name])
        else:
            print("Equipment not found.")


    elif choice == 2:
        name = input("Enter new equipment name: ")
        if name in inventory:
            print("Equipment already exists! Use option 3 to change quantity.")
        else:
            qty = int(input("Enter initial quantity: "))
            inventory[name] = qty
            print("Equipment added successfully.")

    elif choice == 3:
        name = input("Enter equipment name: ")
        if name in inventory:
            qty = int(input("Enter new quantity: "))
            inventory[name] = qty
            print("Quantity updated.")
        else:
            print("Equipment not found.")

    elif choice == 4:
        name = input("Enter equipment name to delete: ")
        if name in inventory:
            del inventory[name]
            print("Equipment deleted.")
        else:
            print("Equipment not found.")


    elif choice == 5:
        print("\nComplete Inventory:")
        total_units = 0  # Track total units
        for item, qty in inventory.items():
            print(f"{item}: {qty}")
            total_units += qty
        print(f"Total Units in Inventory: {total_units}")  # Display total


    elif choice == 6:
        print("\nReOrder Report (Quantity < 10):")
        reorder_count = 0  # Track how many items need reordering
        for item, qty in inventory.items():
            if qty < 10:
                print(f"{item} needs reorder (Current quantity: {qty})")
                reorder_count += 1
        print(f"Total items needing reorder: {reorder_count}")  # Display count

    elif choice == 7:
        print("Goodbye!")

    else:
        print("Invalid choice. Please enter a number between 1 and 7.")