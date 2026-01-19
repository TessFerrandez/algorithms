from typing import List


class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        all_apples = sum(apple)
        capacity.sort(reverse=True)

        boxes_used = 0
        for box in capacity:
            boxes_used += 1
            all_apples -= box
            if all_apples <= 0:
                return boxes_used


solution = Solution()
assert solution.minimumBoxes([1, 3, 2], [4, 3, 1, 5, 2]) == 2
assert solution.minimumBoxes([5, 5, 5], [2, 4, 2, 7]) == 4
