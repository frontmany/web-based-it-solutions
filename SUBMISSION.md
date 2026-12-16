# ДЗ 3. Сборка и запуск блога

В проекте один шаг установки зависимостей. Docker копирует исходники после него, чтобы правки Python не вызывали повторную установку пакетов.

Запустил `make up`. Для проверки всех шести шагов дополнительно выполнил `docker compose build --no-cache`. Фрагмент вывода чистой сборки

```text
#8 [stage-0 1/6] FROM docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
#8 resolve docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7 0.0s done
#8 CACHED

#9 [stage-0 2/6] COPY --from=ghcr.io/astral-sh/uv:0.13.1 /uv /uvx /bin/
#9 DONE 0.1s

#10 [stage-0 3/6] WORKDIR /app
#10 DONE 0.0s

#11 [stage-0 4/6] COPY pyproject.toml uv.lock .python-version ./
#11 DONE 0.0s

#12 [stage-0 5/6] RUN uv sync --frozen
#12 0.227 Using CPython 3.13.18 interpreter at: /usr/local/bin/python3.13
#12 0.227 Creating virtual environment at: /opt/venv
#12 1.046 Prepared 5 packages in 816ms
#12 1.055 Installed 5 packages in 8ms
#12 1.055  + certifi==2026.10.23
#12 1.055  + charset-normalizer==3.5.2
#12 1.055  + idna==3.20
#12 1.055  + requests==2.34.2
#12 1.055  + urllib3==2.8.0
#12 DONE 1.1s

#13 [stage-0 6/6] COPY . .
#13 DONE 0.0s
```

Затем изменил только текст комментария в `main.py` и повторил `make up`. Docker использовал кэш для обоих шагов с зависимостями.

```text
#10 [stage-0 4/6] COPY pyproject.toml uv.lock .python-version ./
#10 CACHED
#12 [stage-0 5/6] RUN uv sync --frozen
#12 CACHED
```

Выполнил `make shell`, затем в контейнере `python main.py`, `uvx ruff check .` и `uvx ruff format --check .`.

```text
Иван Иванов пишет: Сегодня открыл блог.
Анна Петрова комментирует: Поздравляю с первым постом!
All checks passed!
11 files already formatted
```
