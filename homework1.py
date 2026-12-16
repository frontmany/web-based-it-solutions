class BankAccount:
    """Счёт без возможности уйти в минус."""

    def __init__(self, owner: str, balance: int = 0) -> None:
        self.owner = owner
        self.balance = balance

    @property
    def balance(self) -> int:
        return self._balance

    @balance.setter
    def balance(self, value: int) -> None:
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

    def withdraw(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        self.balance -= amount


class Shape:
    def area(self) -> float:
        raise NotImplementedError


class Circle(Shape):
    PI = 3.14

    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return self.PI * self.radius**2


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Book:
    def __init__(self, title: str, author: str) -> None:
        self.title = title
        self.author = author


class Library:
    def __init__(self) -> None:
        self._books: list[Book] = []

    def add_book(self, book: Book) -> None:
        if not isinstance(book, Book):
            raise TypeError("Expected a Book")
        self._books.append(book)

    def find_by_author(self, author: str) -> list[Book]:
        return [book for book in self._books if book.author == author]

    def count(self) -> int:
        return len(self._books)


if __name__ == "__main__":
    account = BankAccount("Анна", 100)
    account.deposit(50)
    account.withdraw(20)
    print("Баланс", account.balance)
    for shape in (Circle(2), Rectangle(3, 4)):
        print("Площадь", shape.area())
    library = Library()
    library.add_book(Book("Каштанка", "Чехов"))
    print("Всего книг", library.count())
    for book in library.find_by_author("Чехов"):
        print(book.title)
