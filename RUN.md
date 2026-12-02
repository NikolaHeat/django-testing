# Запуск

Python 3.12 рекомендуется. В терминале PyCharm из папки с manage.py:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

SQLite используется вместо PostgreSQL для локального запуска без настройки сервера. Исходная логика API сохранена.
