import pytest

from src.sliding_window.lc_219_contains_duplicate_2 import Solution


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        pytest.param(
            [1, 2, 3, 1],
            3,
            True,
            id="leetcode-example-1",
        ),
        pytest.param(
            [1, 0, 1, 1],
            1,
            True,
            id="leetcode-example-2",
        ),
        pytest.param(
            [1, 2, 3, 1, 2, 3],
            2,
            False,
            id="leetcode-example-3",
        ),
    ],
)
def test_normal_case(nums, k, expected):
    actual = Solution().containsNearbyDuplicate(nums, k)
    assert actual == expected
