import pytest

from src.two_pointers.lc_344_reverse_string import Solution


@pytest.mark.parametrize(
    "values, expected",
    [
        pytest.param(
            ["h", "e", "l", "l", "o"],
            ["o", "l", "l", "e", "h"],
            id="leetcode-example-1",
        ),
        pytest.param(
            ["H", "a", "n", "n", "a", "h"],
            ["h", "a", "n", "n", "a", "H"],
            id="leetcode-example-2",
        ),
        pytest.param(
            ["a"],
            ["a"],
            id="single-character",
        ),
        pytest.param(
            ["a", "b"],
            ["b", "a"],
            id="two-characters",
        ),
        pytest.param(
            ["a", "b", "c"],
            ["c", "b", "a"],
            id="odd-length",
        ),
        pytest.param(
            ["a", "a", "a"],
            ["a", "a", "a"],
            id="identical-characters",
        ),
        pytest.param(
            ["a", "b", "a"],
            ["a", "b", "a"],
            id="palindrome",
        ),
    ],
)
def test_normal_case(values: list, expected: list):
    actual = Solution().reverseString(values)
    assert actual == expected
