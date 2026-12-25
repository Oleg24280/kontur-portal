"""Точка входа контейнера для server.py.

1. server.py привязывается к 127.0.0.1 — внутри контейнера это недоступно
   для проброса порта, поэтому адрес привязки заменяется на 0.0.0.0.
   Проверки Host и Origin остаются прежними: портал открывается
   по адресу http://127.0.0.1:8775.
2. При первом запуске server.py спрашивает учебный пароль в терминале.
   Без терминала (docker compose up -d) прочитать его нельзя, поэтому
   выводим подсказку и завершаемся, не создавая пустую базу.
"""
import sys
from pathlib import Path

import server

_original_init = server.PortalServer.__init__


def _container_init(self, address, db, web):
    _original_init(self, ("0.0.0.0", address[1]), db, web)


server.PortalServer.__init__ = _container_init


def data_dir_from_argv(argv):
    for index, value in enumerate(argv):
        if value == "--data-dir" and index + 1 < len(argv):
            return Path(argv[index + 1])
        if value.startswith("--data-dir="):
            return Path(value.split("=", 1)[1])
    return Path(server.__file__).resolve().parent / "runtime"


if __name__ == "__main__":
    data_dir = data_dir_from_argv(sys.argv[1:])
    if not (data_dir / "portal.sqlite3").exists() and not sys.stdin.isatty():
        print("Первый запуск: база ещё не создана, а учебный пароль нужно ввести вручную.")
        print("Выполните интерактивно: docker compose run --rm -it portal")
        print("Затем запустите: docker compose up -d")
        sys.exit(1)
    server.main()
