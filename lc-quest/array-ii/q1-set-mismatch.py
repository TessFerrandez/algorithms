from typing import List


class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        def get_duplicate():
            visited = set()
            for num in nums:
                if num in visited:
                    return num
                visited.add(num)

        n = len(nums)
        expected_sum = n * (1 + n) // 2
        actual_sum = sum(nums)

        duplicate = get_duplicate()
        missing = duplicate + expected_sum - actual_sum

        return [duplicate, missing]


solution = Solution()
assert solution.findErrorNums([1,2,2,4]) == [2,3]
assert solution.findErrorNums([1,1]) == [1,2]
assert solution.findErrorNums([2,3,2]) == [2,1]
