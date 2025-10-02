import pytest
from tasks.next_greater import next_greater_elements


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3], [2, 3, -1]),
        ([3, 2, 1], [-1, -1, -1]),
        ([1, 1, 1], [-1, -1, -1]),
        ([2, 1, 2, 4, 3], [4, 2, 4, -1, -1]),
        ([5], [-1]),
        ([1, 3, 2, 4], [3, 4, 4, -1]),
        ([2, 1, 2, 4, 3], [4, 2, 4, -1, -1]),
    ],
)
def test_next_greater_elements(nums, expected):
    assert next_greater_elements(nums) == expected
