from shop.user import User


class FeedbackForm:
    """Обращение покупателя в поддержку."""

    def __init__(self, user: User, message: str) -> None:
        self.user = user
        self.message = message

    def summary(self) -> str:
        return f"{self.user.contact()}: {self.message}"
