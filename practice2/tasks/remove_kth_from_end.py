"""
Задача: удалить k-й элемент с конца в односвязном списке за один проход.
Дан указатель на голову списка, каждый узел содержит поля value и next.
Нужно вернуть новую голову. Если k некорректно (k < 1 или больше длины списка), выбросить ValueError.
Требования: один проход по списку, временная сложность O(n), дополнительная память O(1).
"""

from typing import Optional, Protocol


class SLLNode(Protocol):
    """Минимальный интерфейс узла односвязного списка."""

    value: Optional[int]
    next: Optional["SLLNode"]


def remove_kth_from_end(head: Optional[SLLNode], k: int) -> Optional[SLLNode]:
    raise NotImplementedError()
