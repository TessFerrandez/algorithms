from typing import List


class Solution:
    def findDiagonalOrder(self, matrix: List[List[int]]) -> List[int]:
        """
        Returns the elements of the matrix in diagonal order.

        Args:
            matrix (List[List[int]]): A 2D list representing the matrix.

        Returns:
            List[int]: A list of integers representing the diagonal traversal of the matrix.
        """
        # Check for empty matrix or empty rows to avoid index errors.
        if not matrix or not matrix[0]:
            return []

        result = []

        rows, cols = len(matrix), len(matrix[0])
        for diagonal in range(rows + cols - 1):
            if diagonal % 2 == 0:
                row = min(diagonal, rows - 1)
                col = diagonal - row

                while row >= 0 and col < cols:
                    result.append(matrix[row][col])
                    row -= 1
                    col += 1
            else:
                col = min(diagonal, cols - 1)
                row = diagonal - col
                while col >= 0 and row < rows:
                    result.append(matrix[row][col])
                    row += 1
                    col -= 1

        return result


solution = Solution()
assert(solution.findDiagonalOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 4, 7, 5, 3, 6, 8, 9])
assert(solution.findDiagonalOrder([[1, 2], [3, 4]]) == [1, 2, 3, 4])
