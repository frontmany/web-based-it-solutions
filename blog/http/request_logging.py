import logging
from collections.abc import Callable, Iterable
from types import TracebackType
from wsgiref.types import StartResponse, WSGIApplication, WSGIEnvironment

type ExcInfo = tuple[type[BaseException], BaseException, TracebackType] | tuple[None, None, None]


def log_requests(app: WSGIApplication, logger: logging.Logger) -> WSGIApplication:
    def wrapper(environ: WSGIEnvironment, start_response: StartResponse) -> Iterable[bytes]:
        def log_status(
            status: str, headers: list[tuple[str, str]], exc_info: ExcInfo | None = None
        ) -> Callable[[bytes], object]:
            method = environ.get("REQUEST_METHOD", "-")
            path = environ.get("PATH_INFO", "-")
            logger.info("%s %s %s", method, path, status.split()[0])
            if exc_info is None:
                return start_response(status, headers)
            return start_response(status, headers, exc_info)

        return app(environ, log_status)

    return wrapper
