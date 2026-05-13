from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name, type_):
        self.name = name
        self.type = type_

    def describe(self):
        return f"{self.name} is a {self.type} type Creature"

    @abstractmethod
    def attack(self):
        pass
