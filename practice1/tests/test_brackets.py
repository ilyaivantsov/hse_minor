import pytest
from tasks.brackets import is_brackets_balanced


@pytest.mark.parametrize(
    "s",
    [
        "",
        "()",
        "[]",
        "{}",
        "()[]{}",
        "([{}])",
        "([a+b]*{c/d})",
    ],
)
def test_balanced(s):
    assert is_brackets_balanced(s) is True


@pytest.mark.parametrize(
    "s",
    [
        "(",
        "([)]",
        "(((",
        "())",
        "][",
        "({])",
        "([)",
    ],
)
def test_unbalanced(s):
    assert is_brackets_balanced(s) is False
