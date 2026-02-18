from smart_device import SmartLight, SmartThermostat, SmartLock
from operations import operate_all

devices = []

print("Program starting.")

while True:
    print("\nMenu:")
    print("1 - Add Smart Device")
    print("2 - Operate Devices")
    print("0 - Exit")

    choice = input("Your choice: ")

    if choice == "1":
        print("\nChoose device type:")
        print("1 - SmartLight")
        print("2 - SmartThermostat")
        print("3 - SmartLock")

        dtype = input("Type: ")
        name = input("Device name: ")

        if dtype == "1":
            brightness = int(input("Brightness (0–100): "))
            devices.append(SmartLight(name, brightness))
        elif dtype == "2":
            temp = float(input("Temperature (°C): "))
            devices.append(SmartThermostat(name, temp))
        elif dtype == "3":
            devices.append(SmartLock(name))
        else:
            print("Invalid device type.")
            continue

        print(f"{name} added successfully.")

    elif choice == "2":
        if not devices:
            print("No devices added yet.")
        else:
            operate_all(devices)

    elif choice == "0":
        print("Program ending.")
        break

    else:
        print("Invalid choice.")
