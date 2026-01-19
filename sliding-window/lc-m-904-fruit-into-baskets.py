from typing import List


class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        left = 0
        fruit_count = {}
        max_fruits = 0

        for right in range(len(fruits)):
            fruit = fruits[right]
            fruit_count[fruit] = fruit_count.get(fruit, 0) + 1

            while len(fruit_count) > 2:
                left_fruit = fruits[left]
                fruit_count[left_fruit] -= 1
                if fruit_count[left_fruit] == 0:
                    del fruit_count[left_fruit]
                left += 1

            current_window_size = right - left + 1
            max_fruits = max(max_fruits, current_window_size)
        return max_fruits


solution = Solution()
assert solution.totalFruit([1, 2, 1]) == 3
assert solution.totalFruit([0, 1, 2, 2]) == 3
assert solution.totalFruit([1, 2, 3, 2, 2]) == 4
assert solution.totalFruit([3, 3, 3, 1, 2, 1, 2, 3, 3, 4]) == 4
