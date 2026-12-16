import logging
from collections.abc import Iterator
from pathlib import Path

import pytest

import bootstrap


@pytest.mark.parametrize(
    ("value", "expected"),
    [("1", True), ("true", True), ("YES", True), ("0", False), ("", False), ("off", False)],
)
def test_it_reads_env_flag(monkeypatch: pytest.MonkeyPatch, value: str, expected: bool) -> None:
    monkeypatch.setenv("FLAG", value)

    assert bootstrap.env_flag("FLAG") is expected


def test_it_treats_missing_flag_as_false(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("FLAG", raising=False)

    assert bootstrap.env_flag("FLAG") is False


@pytest.fixture
def logs(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[Path]:
    monkeypatch.setattr(bootstrap, "BASE_DIR", tmp_path)
    monkeypatch.setenv("LOG_TO_FILES", "1")
    monkeypatch.delenv("LOG_TO_CONSOLE", raising=False)
    monkeypatch.delenv("LOG_LEVEL", raising=False)

    yield tmp_path / "logs"

    logger = logging.getLogger("blog")
    for handler in logger.handlers:
        handler.close()
    logger.handlers.clear()


def test_it_separates_messages_and_errors(logs: Path) -> None:
    logger = bootstrap.build_logger()

    logger.info("Обычная запись")
    logger.error("Ошибка записи")

    main = (logs / "blog.log").read_text(encoding="utf-8")
    errors = (logs / "blog.error.log").read_text(encoding="utf-8")
    assert "Обычная запись" in main
    assert "Обычная запись" not in errors
    assert "Ошибка записи" in errors
    assert "Ошибка записи" not in main


def test_it_uses_null_handler_without_flags(logs: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("LOG_TO_FILES")

    logger = bootstrap.build_logger()

    assert logger.level == logging.DEBUG
    assert len(logger.handlers) == 1
    assert isinstance(logger.handlers[0], logging.NullHandler)
    assert not logs.exists()


@pytest.mark.parametrize(("level", "visible"), [("iNfo", True), ("WARNING", False)])
def test_it_filters_info_by_level(
    logs: Path, monkeypatch: pytest.MonkeyPatch, level: str, visible: bool
) -> None:
    monkeypatch.setenv("LOG_LEVEL", level)
    logger = bootstrap.build_logger()

    logger.info("Проверка уровня")

    text = (logs / "blog.log").read_text(encoding="utf-8")
    assert ("Проверка уровня" in text) is visible


def test_it_rejects_unknown_log_level(logs: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOG_LEVEL", "loud")

    with pytest.raises(ValueError, match="Invalid LOG_LEVEL: LOUD"):
        bootstrap.build_logger()

    assert not logs.exists()


def test_it_rotates_both_logs(logs: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(bootstrap, "LOG_MAX_BYTES", 200)
    monkeypatch.setattr(bootstrap, "LOG_BACKUP_COUNT", 2)
    logger = bootstrap.build_logger()

    for number in range(20):
        logger.info("Запись %d", number)
        logger.error("Ошибка %d", number)

    for name in ("blog.log", "blog.error.log"):
        assert (logs / f"{name}.1").is_file()
        assert (logs / f"{name}.2").is_file()
        assert not (logs / f"{name}.3").exists()


def test_it_closes_previous_files(logs: Path) -> None:
    logger = bootstrap.build_logger()
    previous = list(logger.handlers)
    assert len(previous) == 2

    bootstrap.build_logger()

    for handler in previous:
        assert isinstance(handler, logging.FileHandler)
        assert handler.stream is None
