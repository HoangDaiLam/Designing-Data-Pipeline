from data_pipeline import DataPipeline
from iot_device import TemperatureSensor, HumiditySensor, MotionSensor

pipeline = DataPipeline()

print("Program starting.")

while True:
    print("\nMenu:")
    print("1 - Add IoT Device")
    print("2 - Serialize Data")
    print("3 - Deserialize Data")
    print("4 - Encrypt Data")
    print("5 - Decrypt Data")
    print("0 - Exit")

    choice = input("Your choice: ")

    if choice == "1":
        print("Choose device type:")
        print("1 - TemperatureSensor")
        print("2 - HumiditySensor")
        print("3 - MotionSensor")

        dtype = input("Type: ")

        deviceId = input("Device ID: ")
        location = input("Location: ")
        data = float(input("Data value: "))

        if dtype == "1":
            dev = TemperatureSensor(deviceId, location, data)
        elif dtype == "2":
            dev = HumiditySensor(deviceId, location, data)
        elif dtype == "3":
            dev = MotionSensor(deviceId, location, data)
        else:
            print("Invalid device type.")
            continue

        pipeline.addDevice(dev)
        print("Device added.")

    elif choice == "2":
        pipeline.serialize("devices.csv")
        print("Data serialized.")

    elif choice == "3":
        pipeline.deserialize("devices.csv")
        print("Data deserialized.")

    elif choice == "4":
        pipeline.encrypt("devices.csv")
        print("Data encrypted.")

    elif choice == "5":
        pipeline.decrypt("devices.csv")
        print("Data decrypted.")

    elif choice == "0":
        print("Program ending.")
        break

    else:
        print("Invalid choice.")
