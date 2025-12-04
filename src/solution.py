from collections import deque
from typing import List


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    """Return max for each sliding window of size k.

    Uses a deque to keep indexes of elements in decreasing order so front is max.
    Time: O(n), Space: O(k)
    """
    if k == 0:
        return []
    n = len(nums)
    if n == 0:
        return []
    if k == 1:
        return nums.copy()

    dq = deque()  # holds indexes, nums[dq[i]] decreasing
    res = []

    for i, v in enumerate(nums):
        # remove indexes out of the window
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        # maintain decreasing order in deque
        while dq and nums[dq[-1]] < v:
            dq.pop()

        dq.append(i)

        # append to results once we've processed the first window
        if i >= k - 1:
            res.append(nums[dq[0]])

    return res


if __name__ == "__main__":
    # quick demonstration with the sample
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    print(max_sliding_window(nums, k))
