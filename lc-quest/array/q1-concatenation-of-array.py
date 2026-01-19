from typing import List


class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums + nums


solution = Solution()
assert solution.getConcatenation([1, 2, 3]) == [1, 2, 3, 1, 2, 3]
assert solution.getConcatenation([4, 5, 6]) == [4, 5, 6, 4, 5, 6]