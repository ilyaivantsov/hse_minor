import pytest
from tasks.rpn import evaluate_rpn


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("2 3 +", 5),
        ("2 3 + 4 *", 20),
        ("6 7 8 + 3 * +", 51),
        ("5 1 2 + 4 * + 3 -", 14),
        ("15 7 1 1 + - / 3 * 2 1 1 + + -", 5),
    ],
)
def test_evaluate_rpn(expression, expected):
    assert evaluate_rpn(expression) == expected


@pytest.mark.parametrize(
    "expression",
    [
        "2 +",  # недостаточно операндов
        "+",  # некорректный порядок
    ],
)
def test_invalid_expression(expression):
    with pytest.raises(ValueError):
        evaluate_rpn(expression)
