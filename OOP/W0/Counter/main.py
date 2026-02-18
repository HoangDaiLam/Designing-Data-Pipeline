from counter import Counter

counter = Counter()

while True:
    print("\nChoose an action:")
    print("1. Add count")
    print("2. Get count")
    print("3. Zero count")
    print("4. Exit program")

    choice = input("Enter your choice: ")

    if choice == "1":
        counter.addCount()
        print("Count increased.")
    elif choice == "2":
        print("Current count:", counter.getCount())
    elif choice == "3":
        counter.zeroCount()
        print("Count reset to 0.")
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice, try again.")
