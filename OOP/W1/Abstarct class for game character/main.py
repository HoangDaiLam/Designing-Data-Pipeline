from game_character import Warrior, Mage, Archer
from battle import simulate_battle

characters = []

print("Program starting.")

while True:
    print("\nMenu:")
    print("1 - Create Character")
    print("2 - Simulate Battle")
    print("0 - Exit")

    choice = input("Your choice: ")

    if choice == "1":
        print("\nChoose character type:")
        print("1 - Warrior")
        print("2 - Mage")
        print("3 - Archer")

        ctype = input("Type: ")
        name = input("Character name: ")

        if ctype == "1":
            characters.append(Warrior(name))
        elif ctype == "2":
            characters.append(Mage(name))
        elif ctype == "3":
            characters.append(Archer(name))
        else:
            print("Invalid character type.")
            continue

        print(f"{name} created successfully.")

    elif choice == "2":
        if not characters:
            print("No characters created yet.")
        else:
            simulate_battle(characters)

    elif choice == "0":
        print("Program ending.")
        break

    else:
        print("Invalid choice.")
