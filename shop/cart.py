from shop.product import Product


class Cart:
    """Корзина хранит выбранные товары."""

    def __init__(self) -> None:
        self.products: list[Product] = []

    def add(self, product: Product) -> None:
        self.products.append(product)

    def total(self) -> int:
        return sum(item.price + item.delivery_cost() for item in self.products)

    def __len__(self) -> int:
        return len(self.products)

    def __str__(self) -> str:
        return f"Товаров в корзине {len(self)}, к оплате {self.total()} руб."
