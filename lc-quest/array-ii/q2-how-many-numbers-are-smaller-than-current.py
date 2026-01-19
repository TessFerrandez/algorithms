from typing import List


class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        sorted_nums = sorted(nums)
        smaller = {}

        for i in range(len(sorted_nums)):
            if sorted_nums[i] not in smaller:
                smaller[sorted_nums[i]] = i
        return [smaller[num] for num in nums]


solution = Solution()
assert solution.smallerNumbersThanCurrent([8, 0, 2, 2, 3]) == [4, 0, 1, 1, 3]
assert solution.smallerNumbersThanCurrent([6, 5, 4, 8]) == [2, 1, 0, 3]
assert solution.smallerNumbersThanCurrent([7, 7, 7, 7]) == [0, 0, 0, 0]
