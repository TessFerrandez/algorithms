from typing import List


class Solution:
    def numMagicSquaresInside(self, grid: List[List[int]]) -> int:
        def center_is_five(row, col) -> bool:
            return grid[row + 1][col + 1] == 5

        def has_all_numbers_from_1_to_9(row, col) -> bool:
            nums = set()
            for dx in range(3):
                for dy in range(3):
                    num = grid[row + dx][col + dy]
                    if num < 1 or num > 9 or num in nums:
                        return False
                    nums.add(num)
            return True

        def sum_to_15(row, col) -> bool:
            return (grid[row][col] + grid[row][col + 1] + grid[row][col + 2] == 15 and
                    grid[row + 1][col] + grid[row + 1][col + 1] + grid[row + 1][col + 2] == 15 and
                    grid[row + 2][col] + grid[row + 2][col + 1] + grid[row + 2][col + 2] == 15 and
                    grid[row][col] + grid[row + 1][col] + grid[row + 2][col] == 15 and
                    grid[row][col + 1] + grid[row + 1][col + 1] + grid[row + 2][col + 1] == 15 and
                    grid[row][col + 2] + grid[row + 1][col + 2] + grid[row + 2][col + 2] == 15 and
                    grid[row][col] + grid[row + 1][col + 1] + grid[row + 2][col + 2] == 15 and
                    grid[row][col + 2] + grid[row + 1][col + 1] + grid[row + 2][col] == 15)

        count_valid = 0

        for row in range(len(grid) - 2):
            for col in range(len(grid[0]) - 2):
                if not center_is_five(row, col):
                    continue

                if not has_all_numbers_from_1_to_9(row, col):
                    continue

                if sum_to_15(row, col):
                    count_valid += 1

        return count_valid


solution = Solution()
assert solution.numMagicSquaresInside([[4, 3, 8, 4],
                                       [9, 5, 1, 9],
                                       [2, 7, 6, 2]]) == 1
assert solution.numMagicSquaresInside([[8, 1, 6],
                                       [3, 5, 7],
                                       [4, 9, 2]]) == 1
assert solution.numMagicSquaresInside([[ 8, 0, 7, 4, 3, 2],
                                       [ 1,10, 4, 4, 3, 8],
                                       [ 8, 5, 2, 9, 5, 1],
                                       [ 6, 0, 9, 2, 7, 6],
                                       [ 9, 0, 6, 9, 5, 1],
                                       [ 4, 2, 1, 4, 3, 8]]) == 2
