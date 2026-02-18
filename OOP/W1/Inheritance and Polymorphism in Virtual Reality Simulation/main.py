from entity import Player, NPC, Object
from interactions import interact_with_all

entities = []

print("Program starting.")

while True:
    print("\nMenu:")
    print("1 - Add Entity")
    print("2 - Interact with Entities")
    print("3 - Exit")

    choice = input("Your choice: ")

    if choice == "1":
        print("\nChoose entity type:")
        print("1 - Player")
        print("2 - NPC")
        print("3 - Object")

        etype = input("Type: ")
        name = input("Name: ")

        x = int(input("Position X: "))
        y = int(input("Position Y: "))
        pos = (x, y)

        if etype == "1":
            health = int(input("Health: "))
            entities.append(Player(name, pos, health))
        elif etype == "2":
            dialogue = input("Dialogue: ")
            entities.append(NPC(name, pos, dialogue))
        elif etype == "3":
            desc = input("Description: ")
            entities.append(Object(name, pos, desc))
        else:
            print("Invalid entity type.")
            continue

        print(f"{name} added successfully.")

    elif choice == "2":
        if not entities:
            print("No entities added yet.")
        else:
            interact_with_all(entities)

    elif choice == "3":
        print("Program ending.")
        break

    else:
        print("Invalid choice.")
