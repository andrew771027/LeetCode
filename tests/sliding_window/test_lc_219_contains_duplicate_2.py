import pytest
from hypothesis import given
from hypothesis import strategies as st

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
        pytest.param(
            [1, 2, 3, 1, 1],
            1,
            True,
            id="update-last-seen",
        ),
        pytest.param(
            [1, 2, 3, 1],
            2,
            False,
            id="distance-exceeds-k",
        ),
        pytest.param(
            [1, 2, 3, 1],
            4,
            True,
            id="distance-less-than-k",
        ),
        pytest.param(
            [1, 1],
            0,
            False,
            id="zero-distance",
        ),
        pytest.param(
            [1],
            1,
            False,
            id="single-element",
        ),
        pytest.param(
            [1, 2, 3, 4],
            10,
            False,
            id="no-duplicates",
        ),
        pytest.param(
            [-1, -2, -1],
            2,
            True,
            id="negative-values",
        ),
        pytest.param(
            [0, 0],
            1,
            True,
            id="duplicate-zeros",
        ),
    ],
)
def test_normal_case(nums, k, expected):
    actual = Solution().solution_1(nums, k)
    assert actual == expected


def contains_nearby_duplicate_oracle(
    nums: list[int],
    k: int,
) -> bool:

    for i in range(len(nums)):

        for j in range(i + 1, len(nums)):

            if nums[i] == nums[j] and abs(i - j) <= k:

                return True

    return False


@given(
    nums=st.lists(
        st.integers(min_value=-10, max_value=10),
        min_size=1,
        max_size=50,
    ),
    k=st.integers(
        min_value=0,
        max_value=60,
    ),
)
def test_contains_nearby_duplicate_property(
    nums: list[int],
    k: int,
) -> None:

    actual = Solution().soultion_2(nums, k)

    expected = contains_nearby_duplicate_oracle(nums, k)

    assert actual == expected
