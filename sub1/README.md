# mywikimodule

Тестовый Python-модуль, который хранится в подпапке `sub1` репозитория
[GitHub Wiki](https://github.com/lg-tv/rpc.wiki) и устанавливается напрямую из git —
без публикации на PyPI.

## Установка

```bash
pip install "git+https://github.com/lg-tv/rpc.wiki.git@master#subdirectory=sub1"
```

Фрагмент `#subdirectory=sub1` обязателен: `pyproject.toml` лежит не в корне
репозитория, и без него pip не найдёт проект.

Вместо `@master` можно указать тег или хеш коммита — тогда установка будет
зафиксирована на конкретной версии кода.

## Использование

```python
from mywikimodule import hello_from_wiki, WikiCalculator

print(hello_from_wiki())
print(WikiCalculator().add(2, 3))
```

## Разработка

Так как версия пакета (`0.1.0`) не меняется от коммита к коммиту, при
переустановке после `git push` pip может взять закэшированный wheel:

```bash
pip install --force-reinstall --no-cache-dir \
  "git+https://github.com/lg-tv/rpc.wiki.git@master#subdirectory=sub1"
```
