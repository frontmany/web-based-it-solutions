# Web Based IT Solutions

Учебный проект по курсу разработки информационных решений на базе веб технологий. В рамках проекта реализована серверная часть приложения на Python, организована работа с базой данных SQLite, разработан HTTP API, настроены логирование, тестирование и запуск приложения в Docker.

## Запуск

```bash
docker compose build
docker compose run app python shop_run.py
```

## Дополнительные примеры

```bash
docker compose run app python payment.py
docker compose run app python money.py
```
