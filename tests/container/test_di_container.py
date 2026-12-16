import sqlite3
from contextlib import closing

import pytest

from blog.container.di_container import DIContainer
from blog.container.fixtures import (
    A,
    OptionalNode,
    SomeClassDependingOnAnother,
    SomeClassWithDefault,
    SomeClassWithoutDependencies,
    SomeClassWithParameter,
    SomeClassWithStringAnnotation,
    WithoutAnnotation,
)
from blog.exceptions import NotFoundException
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.repositories.users.interface import UsersRepository
from blog.repositories.users.sqlite import SqliteUsersRepository


def test_it_throws_an_exception_if_cannot_resolve_type() -> None:
    container = DIContainer()

    with pytest.raises(
        NotFoundException,
        match="Cannot resolve type: blog.repositories.users.interface.UsersRepository",
    ):
        container.get(UsersRepository)


def test_it_does_not_resolve_builtin_types() -> None:
    container = DIContainer()

    with pytest.raises(NotFoundException, match="Cannot resolve type: builtins.int"):
        container.get(SomeClassWithParameter)


def test_it_resolves_class_without_dependencies() -> None:
    container = DIContainer()

    assert isinstance(container.get(SomeClassWithoutDependencies), SomeClassWithoutDependencies)


def test_it_resolves_class_by_contract() -> None:
    container = DIContainer()
    container.bind(UsersRepository, InMemoryUsersRepository)

    assert isinstance(container.get(UsersRepository), InMemoryUsersRepository)


def test_it_returns_predefined_object() -> None:
    container = DIContainer()
    predefined = SomeClassWithParameter(12)
    container.bind(SomeClassWithParameter, predefined)

    assert container.get(SomeClassWithParameter) is predefined


def test_it_resolves_class_with_dependencies() -> None:
    container = DIContainer()
    value = 12
    container.bind(SomeClassWithParameter, SomeClassWithParameter(value))

    obj = container.get(SomeClassDependingOnAnother)

    assert isinstance(obj.one, SomeClassWithoutDependencies)
    assert obj.two.value == value


def test_it_resolves_string_annotations() -> None:
    container = DIContainer()

    obj = container.get(SomeClassWithStringAnnotation)

    assert isinstance(obj.dependency, SomeClassWithoutDependencies)


def test_it_uses_default_value_when_type_cannot_be_resolved() -> None:
    container = DIContainer()

    assert container.get(SomeClassWithDefault).value == 5


def test_it_reports_whether_it_has_type() -> None:
    container = DIContainer()

    assert container.has(SomeClassWithoutDependencies) is True
    assert container.has(UsersRepository) is False


def test_it_reports_the_dependency_cycle() -> None:
    container = DIContainer()

    with pytest.raises(NotFoundException, match="^Circular dependency: A -> B -> A$"):
        container.get(A)

    assert container.has(A) is False


def test_it_clears_the_stack_after_a_cycle() -> None:
    container = DIContainer()

    with pytest.raises(NotFoundException):
        container.get(A)

    assert container._resolving == []
    assert isinstance(container.get(SomeClassWithoutDependencies), SomeClassWithoutDependencies)


def test_it_uses_the_default_to_break_an_optional_cycle() -> None:
    container = DIContainer()

    assert container.get(OptionalNode).parent is None


def test_it_reuses_a_singleton() -> None:
    container = DIContainer()
    container.singleton(UsersRepository, InMemoryUsersRepository)

    first = container.get(UsersRepository)

    assert isinstance(first, InMemoryUsersRepository)
    assert container.get(UsersRepository) is first


def test_it_creates_new_instances_for_regular_bindings() -> None:
    container = DIContainer()
    container.bind(UsersRepository, InMemoryUsersRepository)

    assert container.get(UsersRepository) is not container.get(UsersRepository)


def test_it_has_a_bound_interface() -> None:
    container = DIContainer()
    container.bind(UsersRepository, InMemoryUsersRepository)

    assert container.has(UsersRepository) is True


def test_it_rejects_an_unresolvable_binding() -> None:
    container = DIContainer()
    container.bind(UsersRepository, WithoutAnnotation)

    # has пытается создать объект, поэтому одной привязки недостаточно.
    assert container.has(UsersRepository) is False


def test_it_reports_a_missing_sqlite_connection() -> None:
    container = DIContainer()

    with pytest.raises(NotFoundException, match=r"sqlite3\.Connection"):
        container.get(SqliteUsersRepository)


def test_it_detects_a_cycle_in_bindings() -> None:
    container = DIContainer()
    container.bind(A, SomeClassWithoutDependencies)
    container.bind(SomeClassWithoutDependencies, A)

    with pytest.raises(NotFoundException, match="A -> SomeClassWithoutDependencies -> A"):
        container.get(A)


def test_it_can_retry_after_binding_a_missing_parameter() -> None:
    container = DIContainer()
    assert container.has(SomeClassWithParameter) is False

    container.bind(int, 12)

    assert container.get(SomeClassWithParameter).value == 12


def test_it_builds_a_singleton_with_dependencies() -> None:
    container = DIContainer()
    container.bind(int, 10)
    container.singleton(SomeClassWithParameter, SomeClassWithParameter)

    assert container.get(SomeClassDependingOnAnother).two is container.get(SomeClassWithParameter)
    assert container.get(SomeClassWithParameter).value == 10


def test_it_accepts_an_explicit_sqlite_connection() -> None:
    container = DIContainer()
    with closing(sqlite3.connect(":memory:")) as connection:
        container.bind(sqlite3.Connection, connection)

        assert isinstance(container.get(SqliteUsersRepository), SqliteUsersRepository)
