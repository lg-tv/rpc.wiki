"""Статистика по тексту: количество слов и частоты.

Модуль не зависит от mywikimodule и живёт в подпапке ``sub2`` той же вики.
"""

import re
from collections import Counter

_WORD_RE = re.compile(r"[^\W\d_]+", re.UNICODE)


def words(text):
    """Список слов в нижнем регистре, без цифр и знаков препинания."""
    return _WORD_RE.findall(text.lower())


def count_words(text):
    """Количество слов в тексте."""
    return len(words(text))


def top_words(text, limit=5):
    """Самые частые слова: список пар (слово, количество)."""
    return Counter(words(text)).most_common(limit)
