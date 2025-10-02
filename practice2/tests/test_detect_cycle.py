import pytest
from tasks.detect_cycle import has_cycle


class ListNode:
    """Минимальный узел для проверки алгоритма обнаружения цикла."""

    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


@pytest.mark.parametrize(
    "builder, expected",
    [
        (lambda: None, False),
        (lambda: ListNode(1), False),
        (lambda: _no_cycle([1, 2, 3]), False),
        (lambda: _cycle_two_nodes(), True),
        (lambda: _cycle_tail_to_middle([1, 2, 3, 4]), True),
    ],
)
def test_has_cycle(builder, expected):
    head = builder()
    assert has_cycle(head) is expected


def _no_cycle(values):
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


def _cycle_two_nodes():
    first = ListNode(1)
    second = ListNode(2)
    first.next = second
    second.next = first
    return first


def _cycle_tail_to_middle(values):
    head = None
    prev = None
    nodes = []
    for value in values:
        node = ListNode(value)
        nodes.append(node)
        if head is None:
            head = node
        if prev:
            prev.next = node
        prev = node
    if nodes:
        nodes[-1].next = nodes[len(nodes) // 2]
    return head
