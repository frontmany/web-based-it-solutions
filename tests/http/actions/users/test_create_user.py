import json

import pytest

from blog.http.actions.users.create_user import CreateUser
from blog.repositories.users.in_memory import InMemoryUsersRepository
from tests.http.helpers import make_request


@pytest.mark.parametrize("username", [5, ["a"]])
def test_it_requires_a_string_username(username: object) -> None:
    action = CreateUser(InMemoryUsersRepository())
    body = {"username": username, "first_name": "Иван", "last_name": "Иванов"}

    response = action.handle(make_request("POST", "/users/create", body=body))

    assert response.status == 400
    assert json.loads(response.body())["reason"] == "Expected a string for field: username"
