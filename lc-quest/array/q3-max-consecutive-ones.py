from typing import List


class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones = 0

        curr_ones = 0
        for n in nums:
            if n == 0:
                max_ones = max(max_ones, curr_ones)
                curr_ones = 0
            else:
                curr_ones += 1

        max_ones = max(max_ones, curr_ones)
        return max_ones


solution = Solution()
assert solution.findMaxConsecutiveOnes([1,1,0,1,1,1]) == 3
assert solution.findMaxConsecutiveOnes([1,0,1,1,0,1]) == 2