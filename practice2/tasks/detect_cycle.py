"""
Задача: обнаружение цикла в односвязном списке.
Дан указатель на голову списка, каждый узел содержит поля value и next.
Вернуть True, если в списке есть цикл, иначе False. Оценка O(n) по времени, O(1) по памяти.
"""

from typing import Any, Optional, Protocol


class SLLNode(Protocol):
    value: Any
    next: Optional["SLLNode"]


def has_cycle(head: Optional[SLLNode]) -> bool:
    raise NotImplementedError()
