from typing import List


class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        n = len(nums)
        found = set(nums)
        missing = []
        for i in range(1, n + 1):
            if i not in found:
                missing.append(i)
        return missing


solution = Solution()
assert solution.findDisappearedNumbers([4,3,2,7,8,2,3,1]) == [5, 6]
assert solution.findDisappearedNumbers([1, 1]) == [2]
