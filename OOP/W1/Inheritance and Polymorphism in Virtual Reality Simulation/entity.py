from abc import ABC, abstractmethod

class Entity(ABC):
    def __init__(self, name: str, position: tuple[int, int]):
        self.name = name
        self.position = position

    @abstractmethod
    def interact(self) -> str:
        pass


class Player(Entity):
    def __init__(self, name: str, position: tuple[int, int], health: int = 100):
        super().__init__(name, position)
        self.health = health

    def interact(self) -> str:
        return f"Player {self.name} explores the world at position {self.position}."


class NPC(Entity):
    def __init__(self, name: str, position: tuple[int, int], dialogue: str):
        super().__init__(name, position)
        self.dialogue = dialogue

    def interact(self) -> str:
        return f"NPC {self.name} says: '{self.dialogue}'"


class Object(Entity):
    def __init__(self, name: str, position: tuple[int, int], description: str):
        super().__init__(name, position)
        self.description = description

    def interact(self) -> str:
        return f"Object '{self.name}' at {self.position}: {self.description}"
