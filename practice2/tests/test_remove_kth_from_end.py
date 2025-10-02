import pytest
from tasks.remove_kth_from_end import remove_kth_from_end


class ListNode:
    """Минимальный узел списка для тестов задач на односвязные списки."""

    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build_list(values):
    head = None
    prev = None
    for value in values:
        node = ListNode(value)
        if head is None:
            head = node
        if prev:
            prev.next = node
        prev = node
    return head


def to_python_list(head):
    result = []
    while head:
        result.append(head.value)
        head = head.next
    return result


@pytest.mark.parametrize(
    "values, k, expected",
    [
        ([1, 2, 3], 1, [1, 2]),
        ([10, 20, 30], 3, [20, 30]),
        ([5, 6, 7, 8], 2, [5, 6, 8]),
        ([42], 1, []),
    ],
)
def test_remove_kth_from_end(values, k, expected):
    head = build_list(values)
    new_head = remove_kth_from_end(head, k)
    assert to_python_list(new_head) == expected


@pytest.mark.parametrize(
    "values, k",
    [
        ([], 1),
        ([1, 2, 3], 0),
        ([1, 2, 3], 4),
    ],
)
def test_remove_kth_from_end_invalid(values, k):
    head = build_list(values)
    with pytest.raises(ValueError):
        remove_kth_from_end(head, k)
