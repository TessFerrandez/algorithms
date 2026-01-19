from typing import List


class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        res = []
        for i in range(n):
            res.append(nums[i])
            res.append(nums[i + n])
        return res


solution = Solution()
assert solution.shuffle([2,5,1,3,4,7], 3) == [2,3,5,4,1,7]
