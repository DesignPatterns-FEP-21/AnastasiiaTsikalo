from abc import ABC, abstractmethod

class Container(ABC):
    def __init__(self, id: int, weight: int):
        self.id = id
        self.weight = weight
    
    @abstractmethod
    def consumption(self) -> float:
        pass
    
    def equals(self, other: 'Container') -> bool:
        return (type(self) == type(other) and 
                self.id == other.id and 
                self.weight == other.weight)
    
    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id}, weight={self.weight})"

class BasicContainer(Container):
    def consumption(self) -> float:
        return 2.50 * self.weight

class HeavyContainer(Container):
    def consumption(self) -> float:
        return 3.00 * self.weight

class RefrigeratedContainer(HeavyContainer):
    def consumption(self) -> float:
        return 5.00 * self.weight

class LiquidContainer(HeavyContainer):
    def consumption(self) -> float:
        return 4.00 * self.weight
