# ДЗ 4. Проверка репозиториев

`python check_delete.py` проверяет оба хранилища. Список можно очистить без потери данных в хранилище. После удаления поиск и повторное удаление вызывают `UserNotFoundException`.

`python swap_demo.py` использует словарь, а `python swap_demo.py --sqlite` выбирает SQLite. Оба запуска выводят одних и тех же пользователей.

```text
Пользователь ivan: Иван Иванов
Пользователь anna: Анна Петрова
```

## Дополнительная проверка

- Закрыл соединение без `commit()` после вставки. Исключения не было, после повторного открытия базы получил `After reopening: []`. Транзакция откатилась.
- Повторил логин с другим UUID и получил `sqlite3.IntegrityError: UNIQUE constraint failed: users.username`.
- Запустил `python blog/uuid.py` и получил `ModuleNotFoundError: No module named 'blog'`. При таком запуске Python ищет модули в каталоге скрипта. Из корня проекта подходит `python -m blog.uuid`.
- Вызвал `get_all()` до создания таблицы и получил `sqlite3.OperationalError: no such table: users`.
- Вызвал `UsersRepository()` и получил `TypeError: Can't instantiate abstract class UsersRepository without an implementation for abstract methods 'delete', 'get', 'get_all', 'get_by_username', 'save'`.
