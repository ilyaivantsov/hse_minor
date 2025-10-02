from __future__ import annotations

import random

import pytest

from tasks.print_factory import minimal_print_time


@pytest.mark.parametrize(
    "printers, target, expected",
    [
        ([1], 5, 5),
        ([2, 3], 5, 6),
        ([4, 10], 5, 16),
        ([5, 7], 1, 5),
        ([7, 11, 13], 9, 33),
        ([10**12, 10**12 + 1], 2, 10**12 + 1),
    ],
)
def test_minimal_print_time_examples(printers: list[int], target: int, expected: int):
    data = list(printers)

    assert minimal_print_time(data, target) == expected
    assert data == list(printers)


def _brute_minimal_print_time(printers: list[int], target: int) -> int:
    max_time = max(printers) * target
    for t in range(max_time + 1):
        if sum(t // p for p in printers) >= target:
            return t
    raise AssertionError("bruteforce search failed to find an answer")


@pytest.mark.parametrize("seed", range(5))
def test_minimal_print_time_matches_bruteforce(seed: int):
    rng = random.Random(seed)
    printers = [rng.randint(1, 7) for _ in range(rng.randint(1, 4))]
    target = rng.randint(1, 20)
    data = list(printers)

    assert minimal_print_time(data, target) == _brute_minimal_print_time(printers, target)
    assert data == list(printers)
