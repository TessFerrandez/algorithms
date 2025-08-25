from typing import List


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        height, width = len(matrix), len(matrix[0])
        visited = [[False] * width for _ in range(height)]
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        direction = 0
        result = []
        row, col = 0, 0

        for _ in range(height * width):
            result.append(matrix[row][col])
            visited[row][col] = True

            next_row, next_col = row + directions[direction][0], col + directions[direction][1]
            if 0 <= next_row < height and 0 <= next_col < width and not visited[next_row][next_col]:
                row, col = next_row, next_col
            else:
                direction = (direction + 1) % 4
                row, col = row + directions[direction][0], col + directions[direction][1]

        return result


solution = Solution()
assert solution.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
assert solution.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
assert solution.spiralOrder([[1]]) == [1]
