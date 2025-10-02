from __future__ import annotations

import random

import pytest

from tasks.cable_cutter import max_uniform_cable_length, pieces


def test_pieces_counts_segments_without_mutation():
    lengths = [4, 7, 9]
    snapshot = lengths[:]

    assert pieces(2, lengths) == 9
    assert lengths == snapshot


def test_pieces_handles_empty_input():
    assert pieces(5, []) == 0


@pytest.mark.parametrize(
    "lengths, required, expected",
    [
        ([802, 743, 457, 539], 11, 200),
        ([5, 5, 5], 4, 2),
        ([7, 3], 1, 7),
        ([5, 4], 20, 0),
        ([], 5, 0),
    ],
)
def test_max_uniform_examples(lengths: list[int], required: int, expected: int):
    data = list(lengths)

    assert max_uniform_cable_length(data, required) == expected
    assert data == list(lengths)


def _brute_max_uniform(lengths: list[int], required: int) -> int:
    if not lengths:
        return 0

    best = 0
    upper = max(lengths)
    for candidate in range(1, upper + 1):
        if sum(length // candidate for length in lengths) >= required:
            best = candidate
    return best


@pytest.mark.parametrize("seed", range(5))
def test_max_uniform_matches_bruteforce(seed: int):
    rng = random.Random(seed)
    lengths = [rng.randint(1, 40) for _ in range(rng.randint(1, 5))]
    required = rng.randint(1, sum(lengths))
    data = list(lengths)

    assert max_uniform_cable_length(data, required) == _brute_max_uniform(lengths, required)
    assert data == list(lengths)
