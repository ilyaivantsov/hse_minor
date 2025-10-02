import random

import pytest

from tasks.bubble_sort import bubble_sort
from tasks.selection_sort import selection_sort
from tasks.insertion_sort import insertion_sort


RANDOM = random.Random(2024)
CASES = [
    [],
    [1],
    [3, 2, 1],
    [5, 1, 4, 2, 8],
    [7, 7, 3, 3, 5],
    RANDOM.sample(range(20), 8),
    [RANDOM.randrange(0, 5) for _ in range(10)],
]


def _run_or_skip(func, argument, reason):
    snapshot = list(argument)
    try:
        result = func(argument)
    except NotImplementedError:
        pytest.skip(reason)
    return snapshot, result


@pytest.mark.parametrize('data', CASES)
def test_bubble_sort_matches_builtin(data):
    before, result = _run_or_skip(bubble_sort, data, 'bubble_sort is not implemented yet')
    assert result == sorted(before)
    assert before == list(data)
    if isinstance(data, list) and data:
        assert result is not data


@pytest.mark.parametrize('data', CASES)
def test_selection_sort_matches_builtin(data):
    before, result = _run_or_skip(selection_sort, data, 'selection_sort is not implemented yet')
    assert result == sorted(before)
    assert before == list(data)
    if isinstance(data, list) and data:
        assert result is not data


@pytest.mark.parametrize('data', CASES)
def test_insertion_sort_matches_builtin(data):
    before, result = _run_or_skip(insertion_sort, data, 'insertion_sort is not implemented yet')
    assert result == sorted(before)
    assert before == list(data)
    if isinstance(data, list) and data:
        assert result is not data
