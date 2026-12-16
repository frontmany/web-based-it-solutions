import sqlite3
import sys
from contextlib import closing

from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.repositories.users.interface import UsersRepository
from blog.repositories.users.sqlite import SqliteUsersRepository
from blog.user import User
from blog.uuid import UUID
from init_db import create_schema


def demo(users_repository: UsersRepository) -> None:
    # Интерфейс гарантирует одинаковые методы сохранения и поиска в обоих хранилищах.
    users_repository.save(User(UUID.random(), "ivan", Name("Иван", "Иванов")))
    users_repository.save(User(UUID.random(), "anna", Name("Анна", "Петрова")))
    for username in ("ivan", "anna"):
        print(users_repository.get_by_username(username))


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as connection:
        create_schema(connection)
        sql = SqliteUsersRepository(connection)
        users_repository = sql if "--sqlite" in sys.argv else InMemoryUsersRepository()
        demo(users_repository)
