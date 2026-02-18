from iot_device import TemperatureSensor, HumiditySensor, MotionSensor, IoTDevice

class DataPipeline:
    def __init__(self):
        self.devices = []

    def addDevice(self, device: IoTDevice):
        self.devices.append(device)

    def serialize(self, filename: str):
        with open(filename, "w") as f:
            for d in self.devices:
                f.write(d.serialize() + "\n")

    def deserialize(self, filename: str):
        self.devices = []
        with open(filename, "r") as f:
            for line in f:
                deviceId, location, data, dtype = line.strip().split(",")

                data = float(data)

                if dtype == "TemperatureSensor":
                    obj = TemperatureSensor(deviceId, location, data)
                elif dtype == "HumiditySensor":
                    obj = HumiditySensor(deviceId, location, data)
                elif dtype == "MotionSensor":
                    obj = MotionSensor(deviceId, location, data)
                else:
                    continue

                self.devices.append(obj)

    def encrypt(self, filename: str):
        with open(filename, "r") as f:
            content = f.read()

        encrypted = "".join(chr(ord(c) + 3) for c in content)

        with open(filename, "w") as f:
            f.write(encrypted)

    def decrypt(self, filename: str):
        with open(filename, "r") as f:
            content = f.read()

        decrypted = "".join(chr(ord(c) - 3) for c in content)

        with open(filename, "w") as f:
            f.write(decrypted)
