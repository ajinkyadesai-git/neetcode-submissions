from abc import ABC, abstractmethod


class Coffee(ABC):
    @abstractmethod
    def getCost(self) -> float:
        pass


class SimpleCoffee(Coffee):
    def getCost(self) -> float:
        return 1.1


class CoffeeDecorator(Coffee):
    def __init__(self, coffee: Coffee):
        self._coffee = coffee

    def getCost(self) -> float:
        return self._coffee.getCost()


class MilkDecorator(CoffeeDecorator):
    def __init__(self, coffee: Coffee):
        super().__init__(coffee)

    def getCost(self) -> float:
        return self._coffee.getCost() + 0.5


class SugarDecorator(CoffeeDecorator):
    def __init__(self, coffee: Coffee):
        super().__init__(coffee)

    def getCost(self) -> float:
        return self._coffee.getCost() + 0.2


class CreamDecorator(CoffeeDecorator):
    def __init__(self, coffee: Coffee):
        super().__init__(coffee)

    def getCost(self) -> float:
        return self._coffee.getCost() + 0.7