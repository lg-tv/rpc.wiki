# wikistats

Небольшой модуль со статистикой по тексту. Лежит в подпапке `sub2` репозитория
[GitHub Wiki](https://github.com/lg-tv/rpc.wiki) рядом с `mywikimodule` (`sub1`),
но является отдельным пакетом и от него не зависит.

## Установка

```bash
pip install "git+https://github.com/lg-tv/rpc.wiki.git@master#subdirectory=sub2"
```

Фрагмент `#subdirectory=sub2` обязателен: `pyproject.toml` лежит не в корне
репозитория. Ветку `master` можно заменить на тег или хеш коммита, чтобы
зафиксировать версию.

## Использование

```python
from wikistats import count_words, top_words, words

print(count_words("Мама мыла раму, мама мыла раму"))  # 6
print(top_words("Мама мыла раму, мама мыла раму", 2))
# [('мама', 2), ('мыла', 2)]
```
