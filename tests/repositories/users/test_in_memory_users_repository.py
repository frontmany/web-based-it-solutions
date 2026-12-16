import pytest

from blog.exceptions import UserNotFoundException
from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.user import User
from blog.uuid import UUID


def test_it_finds_saved_user_by_uuid() -> None:
    repository = InMemoryUsersRepository()
    user = User(UUID.random(), "ivan", Name("Иван", "Иванов"))

    repository.save(user)
    found = repository.get(user.uuid)

    assert found == user


def test_it_finds_user_by_username() -> None:
    repository = InMemoryUsersRepository()
    user = User(UUID.random(), "anna", Name("Анна", "Петрова"))
    repository.save(User(UUID.random(), "ivan", Name("Иван", "Иванов")))
    repository.save(user)

    found = repository.get_by_username("anna")

    assert found == user


def test_it_reports_missing_uuid() -> None:
    repository = InMemoryUsersRepository()
    uuid = UUID.random()

    # В тексте и UUID нет спецсимволов регулярных выражений.
    with pytest.raises(UserNotFoundException, match=f"^User not found: {uuid}$"):
        repository.get(uuid)


def test_it_reports_missing_username() -> None:
    repository = InMemoryUsersRepository()

    with pytest.raises(UserNotFoundException, match="^User not found: ivan$"):
        repository.get_by_username("ivan")
