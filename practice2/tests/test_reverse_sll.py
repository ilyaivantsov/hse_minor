import pytest
from tasks.reverse_sll import reverse_sll


class ListNode:
    """Простая реализация узла односвязного списка для тестов."""

    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build_list(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_python_list(head):
    result = []
    while head:
        result.append(head.value)
        head = head.next
    return result


@pytest.mark.parametrize(
    "values, expected",
    [
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [3, 2, 1]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
    ],
)
def test_reverse_sll(values, expected):
    head = build_list(values)
    reversed_head = reverse_sll(head)
    assert to_python_list(reversed_head) == expected
