import logging
from collections.abc import Iterable
from unittest.mock import Mock
from wsgiref.types import StartResponse, WSGIEnvironment

import pytest

from blog.http.request_logging import log_requests


@pytest.mark.parametrize(
    ("method", "path", "status"),
    [
        ("GET", "/nope", "404 Not Found"),
        ("POST", "/users/create", "400 Bad Request"),
        ("GET", "/users/show", "200 OK"),
    ],
)
def test_it_logs_status_and_preserves_response(
    method: str, path: str, status: str, caplog: pytest.LogCaptureFixture
) -> None:
    headers = [("Content-Type", "application/json")]
    body = [b'{"data": {}}']

    def app(environ: WSGIEnvironment, start_response: StartResponse) -> Iterable[bytes]:
        start_response(status, headers)
        return body

    logger = logging.getLogger("test.requests")
    wrapped = log_requests(app, logger)
    start_response = Mock()

    with caplog.at_level(logging.INFO, logger=logger.name):
        response = wrapped({"REQUEST_METHOD": method, "PATH_INFO": path}, start_response)

    assert response is body
    start_response.assert_called_once_with(status, headers)
    assert caplog.record_tuples == [(logger.name, logging.INFO, f"{method} {path} {status[:3]}")]
