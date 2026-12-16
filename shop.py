class User:
    """Покупатель с адресом для уведомлений."""

    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email

    def contact(self) -> str:
        return f"{self.name} <{self.email}>"


class Product:
    """Товар с фиксированной стоимостью доставки."""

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

    def delivery_cost(self) -> int:
        return 200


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


class Cart:
    """Корзина хранит выбранные товары."""

    def __init__(self) -> None:
        self.products: list[Product] = []

    def add(self, product: Product) -> None:
        self.products.append(product)

    def total(self) -> int:
        return sum(item.price + item.delivery_cost() for item in self.products)


class Review:
    """Оценка товара покупателем."""

    def __init__(self, author: User, product: Product, rating: int) -> None:
        self.author = author
        self.product = product
        self.rating = rating

    @property
    def rating(self) -> int:
        return self._rating

    @rating.setter
    def rating(self, value: int) -> None:
        if not 1 <= value <= 5:
            raise ValueError("Rating must be between 1 and 5")
        self._rating = value

    def is_positive(self) -> bool:
        return self.rating >= 4


class FeedbackForm:
    """Обращение покупателя в поддержку."""

    def __init__(self, user: User, message: str) -> None:
        self.user = user
        self.message = message

    def summary(self) -> str:
        return f"{self.user.contact()}: {self.message}"


if __name__ == "__main__":
    user = User("Анна", "anna@example.com")
    book = DigitalProduct("Электронная книга", 350)
    desk = HeavyProduct("Стол", 5000, 15)
    cart = Cart()
    for product in (book, desk):
        cart.add(product)
        print(product.title, "Доставка", product.delivery_cost())
    print("К оплате", cart.total())
    print("Положительный отзыв", Review(user, book, 5).is_positive())
    print(FeedbackForm(user, "Когда привезут стол?").summary())
