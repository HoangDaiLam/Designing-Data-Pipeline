from abc import ABC, abstractmethod

class SmartDevice(ABC):
    def __init__(self, deviceName: str):
        self.deviceName = deviceName
        self.status = "OFF"

    @abstractmethod
    def operate(self) -> str:
        pass


class SmartLight(SmartDevice):
    def __init__(self, deviceName: str, brightness: int = 50):
        super().__init__(deviceName)
        self.brightness = brightness

    def operate(self) -> str:
        self.status = "ON" if self.status == "OFF" else "OFF"
        return f"{self.deviceName} toggled {self.status} at {self.brightness}% brightness."


class SmartThermostat(SmartDevice):
    def __init__(self, deviceName: str, temperature: float = 22.0):
        super().__init__(deviceName)
        self.temperature = temperature

    def operate(self) -> str:
        return f"{self.deviceName} is regulating temperature to {self.temperature}°C."


class SmartLock(SmartDevice):
    def __init__(self, deviceName: str, locked: bool = True):
        super().__init__(deviceName)
        self.locked = locked

    def operate(self) -> str:
        self.locked = not self.locked
        state = "locked" if self.locked else "unlocked"
        return f"{self.deviceName} is now {state}."
