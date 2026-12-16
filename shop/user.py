class User:
    """Покупатель с адресом для уведомлений."""

    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email

    def contact(self) -> str:
        return f"{self.name} <{self.email}>"
