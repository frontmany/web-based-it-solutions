from __future__ import annotations


class Money:
    def __init__(self, amount: int, currency: str = "RUB") -> None:
        self.amount = amount
        self.currency = currency

    def __str__(self) -> str:
        return f"{self.amount} {self.currency}"

    def __repr__(self) -> str:
        return f"Money(amount={self.amount!r}, currency={self.currency!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount and self.currency == other.currency

    def __add__(self, other: Money) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Cannot add different currencies")
        return Money(self.amount + other.amount, self.currency)


if __name__ == "__main__":
    first = Money(5)
    second = Money(7)
    print(first, repr(second))
    print(first == second)
    print(first + second)
    try:
        print(first + Money(10, "USD"))
    except ValueError as error:
        print(error)
