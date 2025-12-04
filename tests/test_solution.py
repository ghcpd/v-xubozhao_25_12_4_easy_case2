import pytest

from src.solution import max_sliding_window


def test_example():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    assert max_sliding_window(nums, 3) == [3, 3, 5, 5, 6, 7]


@pytest.mark.parametrize("nums,k,expected", [
    ([], 3, []),
    ([1], 1, [1]),
    ([5, 4, 3, 2, 1], 2, [5, 4, 3, 2]),
    ([1,2,3,4,5], 5, [5]),
    ([1,2,3,4,5], 1, [1,2,3,4,5]),
    ([1,2,3], 0, []),
])
def test_various(nums, k, expected):
    assert max_sliding_window(nums, k) == expected
