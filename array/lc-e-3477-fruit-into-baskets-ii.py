from typing import List


class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        placed = 0
        for fruit in fruits:
            for i in range(len(baskets)):
                if baskets[i] >= fruit:
                    baskets[i] = 0  # Mark basket as used
                    placed += 1
                    break
        return len(fruits) - placed


solution = Solution()
assert solution.numOfUnplacedFruits([4, 2, 5], [3, 5, 4]) == 1
assert solution.numOfUnplacedFruits([3, 6, 1], [6, 4, 7]) == 0