import json
from collections.abc import Callable
from unittest.mock import Mock
from wsgiref.types import WSGIEnvironment
from wsgiref.util import setup_testing_defaults

import pytest

import http_server


# При импорте открывается общая SQLite. Для изоляции подменяем действия в routes.
def call_application(method: str, path: str) -> tuple[str, dict[str, str], dict[str, object]]:
    environ: WSGIEnvironment = {"REQUEST_METHOD": method, "PATH_INFO": path}
    setup_testing_defaults(environ)
    responses: list[tuple[str, list[tuple[str, str]]]] = []

    def start_response(
        status: str, headers: list[tuple[str, str]], exc_info: object = None
    ) -> Callable[[bytes], None]:
        responses.append((status, headers))
        return lambda data: None

    body = b"".join(http_server.application(environ, start_response))
    [(status, headers)] = responses
    return status, dict(headers), json.loads(body)


def test_it_returns_404_for_unknown_path() -> None:
    status, headers, body = call_application("GET", "/nothing")

    assert status == "404 Not Found"
    assert headers["Content-Type"] == "application/json; charset=utf-8"
    assert "Allow" not in headers
    assert body == {"success": False, "reason": "Route not found: GET /nothing"}


def test_it_lists_allowed_methods_for_known_path() -> None:
    status, headers, body = call_application("POST", "/users/show")

    assert status == "405 Method Not Allowed"
    assert headers["Allow"] == "GET"
    assert body == {"success": False, "reason": "Method not allowed: POST /users/show"}


def test_it_hides_internal_errors(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    action = Mock()
    action.handle.side_effect = RuntimeError("Database unavailable")
    monkeypatch.setitem(http_server.routes["GET"], "/users/show", action)

    status, _, body = call_application("GET", "/users/show")

    assert status == "500 Internal Server Error"
    assert body == {"success": False, "reason": "Internal server error"}
    assert "Database unavailable" in caplog.text
