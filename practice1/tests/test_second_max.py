import pytest

from tasks.second_max import second_max


@pytest.mark.parametrize(
    "xs, expected",
    [
        ([], None),  # нет элементов
        ([7], None),  # один элемент
        ([2, 1], 1),  # два разных
        ([2, 2], None),  # два одинаковых -> нет второго по величине
        ([5, 1, 9, 3, 9, 2], 5),  # дубликаты максимума
        ([1, 3, 3, 2], 2),  # второй по величине среди уникальных
        ([-10, -3, -3, -20], -10),  # отрицательные числа
        ([1, 2, 3, 4], 3),  # монотонно возрастающий
        ([10, 9, 8], 9),  # монотонно убывающий
        ([10**12, 10**15, 10**14], 10**14),  # большие числа
        ([5, 4, 4, 4, 3], 4),  # много дублей второго
        ([5, 5, 5, 4, 4, 3], 4),  # много дублей максимума
        ([7, 7, 7, 7], None),  # все равны
    ],
)
def test_second_max_examples(xs, expected):
    xs_copy = xs[:]  # функция не должна менять вход
    assert second_max(xs) == expected
    assert xs == xs_copy


def _ref_second_max(xs):
    """Эталон через set+sorted: второй среди уникальных, иначе None."""
    uniq = sorted(set(xs))
    return uniq[-2] if len(uniq) >= 2 else None


@pytest.mark.parametrize(
    "xs",
    [
        [0, 1, 2, 3, 4, 5],
        [100, 100, 99, 98, 98, 97],
        [0, 0, 0, -1],
        [2, 3, 2, 3, 2, 3, 1],
        list(range(10000)),  # большой тест: второй = 9998
    ],
)
def test_against_reference(xs):
    assert second_max(xs) == _ref_second_max(xs)


def test_large_unique_sequence():
    xs = list(range(10000))
    assert second_max(xs) == 9998
