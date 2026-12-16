# ДЗ 5. Тестирование

## До реализации default

В коммите `b979bb7` тесты `test_it_returns_default_for_missing_argument` и `test_it_prefers_argument_to_default` упали с одинаковой ошибкой.

```text
TypeError: Arguments.get() got an unexpected keyword argument 'default'
2 failed, 10 passed in 0.02s
```

## Проверка тестов репозитория

Для каждого запуска я вносил одну временную правку в отдельную копию `in_memory.py`. Ниже приведены фрагменты вывода pytest.

- `test_it_finds_saved_user_by_uuid` при возврате `None` из `get` получил `AssertionError: assert None == User(uuid=UUID('2a93c6ce-ee2e-4c7a-92ef-d9c0c22f7557'), username='ivan', name=Name(first_name='Иван', last_name='Иванов'))`.
- `test_it_finds_user_by_username` при замене `==` на `!=` нашёл Ивана вместо Анны. Pytest сообщил `AssertionError` и `Differing attributes: ['uuid', 'username', 'name']`.
- `test_it_reports_missing_uuid` обнаружил замену сообщения исключения.

```text
AssertionError:
- Missing UUID
+ User not found: 858033e9-09ab-44ea-850e-0874a2072815
```

- `test_it_reports_missing_username` обнаружил другую замену сообщения.

```text
AssertionError:
- Missing username
+ User not found: ivan
```

## Итог

`pytest -q --cov=blog.commands --cov=blog.repositories.users.in_memory --cov-report=term-missing --cov-fail-under=100` показал 26 успешных тестов и покрытие 100% для каждого модуля.

Строка `return self._arguments[name]` может вернуть неверное значение даже при полном покрытии. Если заменить её на `return next(iter(self._arguments.values()))`, программа всегда возьмёт первый аргумент. Строка по-прежнему выполнится, а ошибку выявит проверка значения второго аргумента в `test_it_parses_argv`.
