from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    def __init__(self, name: str) -> None:
        self.name = name

    def describe(self) -> None:
        print(self.name)

    @abstractmethod
    def pay(self, amount: int) -> str:
        pass


class CardPayment(PaymentMethod):
    def __init__(self) -> None:
        super().__init__("Банковская карта")

    def pay(self, amount: int) -> str:
        return f"С карты списано {amount} руб."


class CashPayment(PaymentMethod):
    def __init__(self) -> None:
        super().__init__("Наличные")

    def pay(self, amount: int) -> str:
        return f"Получено наличными {amount} руб."


if __name__ == "__main__":
    try:
        PaymentMethod("Оплата")
    except TypeError as error:
        print(error)

    for method in (CardPayment(), CashPayment()):
        method.describe()
        print(method.pay(100))
