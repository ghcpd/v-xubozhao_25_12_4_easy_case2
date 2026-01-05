"""
Sliding Window Maximum Problem

Given an integer array nums and a window size k, find the maximum value 
in the sliding window at each position as it moves from left to right.

Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]

Explanation:
- Window [1,3,-1]: max = 3
- Window [3,-1,-3]: max = 3
- Window [-1,-3,5]: max = 5
- Window [-3,5,3]: max = 5
- Window [5,3,6]: max = 6
- Window [3,6,7]: max = 7
"""

from collections import deque
from typing import List


def maxSlidingWindow(nums: List[int], k: int) -> List[int]:
    """
    Find the maximum value in each sliding window of size k.
    
    Time Complexity: O(n) - each element is added and removed at most once
    Space Complexity: O(k) - deque stores at most k elements
    
    Approach:
    - Use a deque to store indices of elements in decreasing order of their values
    - For each new element:
      1. Remove indices outside the current window
      2. Remove smaller elements from the back (they can't be maximum)
      3. Add the current index to the back
      4. The front of deque contains the index of maximum in current window
    """
    if not nums or k == 0:
        return []
    
    result = []
    window = deque()  # stores indices
    
    for i in range(len(nums)):
        # Remove indices that are outside the current window
        while window and window[0] < i - k + 1:
            window.popleft()
        
        # Remove indices of elements smaller than current element
        # They cannot be maximum in any future window
        while window and nums[window[-1]] < nums[i]:
            window.pop()
        
        # Add current index
        window.append(i)
        
        # The front of deque has the index of maximum for current window
        # Only add to result when window is full (i >= k-1)
        if i >= k - 1:
            result.append(nums[window[0]])
    
    return result


# Test cases
if __name__ == "__main__":
    # Test case 1: Given example
    nums1 = [1, 3, -1, -3, 5, 3, 6, 7]
    k1 = 3
    result1 = maxSlidingWindow(nums1, k1)
    print(f"Input: nums = {nums1}, k = {k1}")
    print(f"Output: {result1}")
    print(f"Expected: [3, 3, 5, 5, 6, 7]")
    print()
    
    # Test case 2: Single element window
    nums2 = [1]
    k2 = 1
    result2 = maxSlidingWindow(nums2, k2)
    print(f"Input: nums = {nums2}, k = {k2}")
    print(f"Output: {result2}")
    print(f"Expected: [1]")
    print()
    
    # Test case 3: Increasing array
    nums3 = [1, 3, 1, 2, 0, 5]
    k3 = 3
    result3 = maxSlidingWindow(nums3, k3)
    print(f"Input: nums = {nums3}, k = {k3}")
    print(f"Output: {result3}")
    print(f"Expected: [3, 3, 2, 5]")
    print()
    
    # Test case 4: All negative numbers
    nums4 = [-1, -3, -5, -2, -4]
    k4 = 2
    result4 = maxSlidingWindow(nums4, k4)
    print(f"Input: nums = {nums4}, k = {k4}")
    print(f"Output: {result4}")
    print(f"Expected: [-1, -3, -2, -2]")
    print()
    
    # Test case 5: Window size equals array length
    nums5 = [7, 2, 4]
    k5 = 3
    result5 = maxSlidingWindow(nums5, k5)
    print(f"Input: nums = {nums5}, k = {k5}")
    print(f"Output: {result5}")
    print(f"Expected: [7]")
