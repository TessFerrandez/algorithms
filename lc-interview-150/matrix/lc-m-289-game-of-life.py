from typing import List


class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        height, width = len(board), len(board[0])
        ALIVE, DEAD = 1, 0
        ALIVE_TO_DEAD, DEAD_TO_LIVE = -1, -2
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)]

        def get_live_neighbors(row, col):
            live_neighbors = 0
            for direction in directions:
                x, y = row + direction[0], col + direction[1]
                if 0 <= x < height and 0 <= y < width and abs(board[x][y]) == 1:
                    live_neighbors += 1
            return live_neighbors

        for row in range(height):
            for col in range(width):
                live_neighbors = get_live_neighbors(row, col)

                if board[row][col] == ALIVE and (live_neighbors < 2 or live_neighbors > 3):
                    board[row][col] = ALIVE_TO_DEAD
                if board[row][col] == DEAD and live_neighbors == 3:
                    board[row][col] = DEAD_TO_LIVE

        for row in range(height):
            for col in range(width):
                if board[row][col] == ALIVE_TO_DEAD:
                    board[row][col] = DEAD
                elif board[row][col] == DEAD_TO_LIVE:
                    board[row][col] = ALIVE


solution = Solution()
matrix = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
solution.gameOfLife(matrix)
assert matrix == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]

matrix = [[1, 1], [1, 0]]
solution.gameOfLife(matrix)
assert matrix == [[1, 1], [1, 1]]
