from shop.cart import Cart
from shop.feedback import FeedbackForm
from shop.product import DigitalProduct as EBook
from shop.product import HeavyProduct
from shop.review import Review
from shop.user import User


if __name__ == "__main__":
    user = User("Анна", "anna@example.com")
    book = EBook("Электронная книга", 350)
    desk = HeavyProduct("Стол", 5000, 15)
    cart = Cart()
    for product in (book, desk):
        cart.add(product)
        print(product.title, "Доставка", product.delivery_cost())
    print(cart)
    print("Положительный отзыв", Review(user, book, 5).is_positive())
    print(FeedbackForm(user, "Когда привезут стол?").summary())
