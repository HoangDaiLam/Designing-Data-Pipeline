from smart_device import SmartDevice

def operate_all(devices: list[SmartDevice]):
    print("\n--- Operating All Devices ---")
    for d in devices:
        print(d.operate())
    print("--- End ---\n")
