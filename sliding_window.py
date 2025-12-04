from collections import deque
from typing import List


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    """
    Return the maximum value in each sliding window of size k over the list nums.

    Runs in O(n) time using a deque (monotonic queue).
    Raises ValueError for invalid k (k <= 0 or k > len(nums)).
    """
    if k <= 0:
        raise ValueError("k must be positive")
    n = len(nums)
    if k > n:
        raise ValueError("k must be <= len(nums)")

    dq: deque[int] = deque()  # store indices of nums, maintaining decreasing values
    result: List[int] = []

    for i, num in enumerate(nums):
        # Remove indices that are out of the current window
        if dq and dq[0] <= i - k:
            dq.popleft()

        # Maintain a decreasing deque: pop smaller values from the right
        while dq and nums[dq[-1]] < num:
            dq.pop()

        dq.append(i)

        # Append the current max once the first window is formed
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


if __name__ == "__main__":
    example_nums = [1, 3, -1, -3, 5, 3, 6, 7]
    example_k = 3
    print(max_sliding_window(example_nums, example_k))
