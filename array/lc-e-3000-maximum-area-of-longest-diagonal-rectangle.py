from typing import List


class Solution:
    def areaOfMaxDiagonal(self, dimensions: List[List[int]]) -> int:
        '''
        Return the area of the rectangle formed by the longest diagonal.
        '''
        max_area = 0
        max_diagonal = 0

        for width, height in dimensions:
            # we should really sqrt but that takes
            # unnecessary time, so we skip it, since
            # we're only interested in relative comparisons
            diagonal = (width ** 2 + height ** 2)
            if diagonal > max_diagonal:
                max_diagonal = diagonal
                max_area = width * height

        return max_area


solution = Solution()
assert solution.areaOfMaxDiagonal([[9, 3], [8, 6]]) == 48
assert solution.areaOfMaxDiagonal([[3, 4], [4, 3]]) == 12
