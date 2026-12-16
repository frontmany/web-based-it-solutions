import logging
import logging.handlers
import os
import sqlite3
import sys
from pathlib import Path

from dotenv import load_dotenv

from blog.container.di_container import DIContainer
from blog.repositories.users.interface import UsersRepository
from blog.repositories.users.sqlite import SqliteUsersRepository

BASE_DIR = Path(__file__).parent
LOG_MAX_BYTES = 1_048_576
LOG_BACKUP_COUNT = 2


def env_flag(name: str) -> bool:
    return os.environ.get(name, "0").strip().lower() in ("1", "true", "yes")


def log_level() -> int:
    value = os.environ.get("LOG_LEVEL", "DEBUG").strip().upper()
    levels = logging.getLevelNamesMapping()
    if value not in levels:
        raise ValueError(f"Invalid LOG_LEVEL: {value}")
    return levels[value]


def file_handler(path: Path, formatter: logging.Formatter) -> logging.handlers.RotatingFileHandler:
    handler = logging.handlers.RotatingFileHandler(
        path, maxBytes=LOG_MAX_BYTES, backupCount=LOG_BACKUP_COUNT, encoding="utf-8"
    )
    handler.setFormatter(formatter)
    return handler


def build_logger() -> logging.Logger:
    logger = logging.getLogger("blog")
    logger.setLevel(log_level())
    for handler in logger.handlers:
        handler.close()
    logger.handlers.clear()
    logger.propagate = False

    formatter = logging.Formatter("[%(asctime)s] %(name)s.%(levelname)s: %(message)s")

    if env_flag("LOG_TO_FILES"):
        logs_dir = BASE_DIR / "logs"
        logs_dir.mkdir(exist_ok=True)

        main_handler = file_handler(logs_dir / "blog.log", formatter)
        main_handler.addFilter(lambda record: record.levelno < logging.ERROR)
        logger.addHandler(main_handler)

        error_handler = file_handler(logs_dir / "blog.error.log", formatter)
        error_handler.setLevel(logging.ERROR)
        logger.addHandler(error_handler)

    if env_flag("LOG_TO_CONSOLE"):
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    if not logger.handlers:
        logger.addHandler(logging.NullHandler())

    return logger


def build_container() -> DIContainer:
    load_dotenv(BASE_DIR / ".env")

    container = DIContainer()

    container.bind(logging.Logger, build_logger())
    db_path = BASE_DIR / os.environ.get("SQLITE_DB_PATH", "blog.sqlite")
    container.bind(sqlite3.Connection, sqlite3.connect(db_path))
    container.bind(UsersRepository, SqliteUsersRepository)

    return container
