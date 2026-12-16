import sqlite3
from contextlib import closing

from blog.exceptions import UserNotFoundException
from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.repositories.users.interface import UsersRepository
from blog.repositories.users.sqlite import SqliteUsersRepository
from blog.user import User
from blog.uuid import UUID
from init_db import create_schema


def check(repository: UsersRepository) -> None:
    assert repository.get_all() == []
    user = User(UUID.random(), "ivan", Name("Иван", "Иванов"))
    repository.save(user)
    users = repository.get_all()
    assert users == [user]
    users.clear()
    assert repository.get_all() == [user]

    repository.delete(user.uuid)
    assert repository.get_all() == []
    for operation in (repository.get, repository.delete):
        try:
            operation(user.uuid)
        except UserNotFoundException:
            continue
        raise AssertionError(f"Expected UserNotFoundException from {operation.__name__}")
    print(type(repository).__name__, "OK")


if __name__ == "__main__":
    check(InMemoryUsersRepository())
    with closing(sqlite3.connect(":memory:")) as connection:
        create_schema(connection)
        check(SqliteUsersRepository(connection))
