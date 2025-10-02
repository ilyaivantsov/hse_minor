"""
Задача: разворот односвязного списка.
Дан указатель на голову списка, каждый узел содержит поля value и next.
Вернуть новую голову списка после разворота. Временная сложность O(n), память O(1).
"""

from typing import Any, Optional, Protocol


class SLLNode(Protocol):
    value: Any
    next: Optional["SLLNode"]


def reverse_sll(head: Optional[SLLNode]) -> Optional[SLLNode]:
    raise NotImplementedError()
