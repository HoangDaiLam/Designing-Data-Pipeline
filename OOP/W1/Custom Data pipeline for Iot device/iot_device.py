# iot_device.py
class IoTDevice:
    def __init__(self, deviceId: str, location: str, data: float):
        self.deviceId = deviceId
        self.location = location
        self.data = data

    def serialize(self) -> str:
        return f"{self.deviceId},{self.location},{self.data},{self.__class__.__name__}"
    
class TemperatureSensor(IoTDevice):
    pass

class HumiditySensor(IoTDevice):
    pass

class MotionSensor(IoTDevice):
    pass

