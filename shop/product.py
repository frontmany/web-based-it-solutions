from abc import ABC, abstractmethod


class Product(ABC):
    """Товар со своим способом доставки."""

    def __init__(self, title: str, price: int) -> None:
        self.title = title
        self.price = price

    @property
    def price(self) -> int:
        return self._price

    @price.setter
    def price(self, value: int) -> None:
        if value <= 0:
            raise ValueError("Price must be positive")
        self._price = value

    @abstractmethod
    def delivery_cost(self) -> int:
        pass


class DigitalProduct(Product):
    """Электронный товар доставляется бесплатно."""

    def delivery_cost(self) -> int:
        return 0


class HeavyProduct(Product):
    """Стоимость доставки тяжёлого товара зависит от его веса."""

    def __init__(self, title: str, price: int, weight_kg: int) -> None:
        super().__init__(title, price)
        if weight_kg <= 0:
            raise ValueError("Weight must be positive")
        self.weight_kg = weight_kg

    def delivery_cost(self) -> int:
        return 50 * self.weight_kg
