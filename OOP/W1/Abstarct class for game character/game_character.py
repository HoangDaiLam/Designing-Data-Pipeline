from abc import ABC, abstractmethod

class GameCharacter(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def attack(self) -> str:
        pass

    @abstractmethod 
    def defend(self) -> str:
        pass


class Warrior(GameCharacter):
    def attack(self):
        return f"{self.name} swings a mighty sword!"

    def defend(self):
        return f"{self.name} blocks with a heavy shield!"


class Mage(GameCharacter):
    def attack(self):
        return f"{self.name} casts a powerful fireball!"

    def defend(self):
        return f"{self.name} conjures a magical barrier!"


class Archer(GameCharacter):
    def attack(self):
        return f"{self.name} fires a precise arrow!"

    def defend(self):
        return f"{self.name} dodges swiftly to avoid damage!"
