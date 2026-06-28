print("====================")
print("     Garden Report")
print("====================")
print()

print("1. Add Plant")
print("2. Exit")
print()

choice = input("choose an option: ")

if choice == "1":
    print()
    name = input("What is your name? ")
    plant = input("what plant would you like to add? ")
    quantity = input("How many did you plant? ")

    print()
    print("=" * 30)
    print("Garden Report".center(30))
    print("=" * 30)
    print("Gardner  :", name)
    print("Plant    :", plant)
    print("Quantity :", quantity)
    print("=" * 30)

elif choice == "2":
    print()
    print("Thank you for using Devi Garden Manager.")

else: 
    print()
    print("Invalid choice. Please choose 1 or 2.")