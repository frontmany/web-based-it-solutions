from shop.product import Product
from shop.user import User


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
