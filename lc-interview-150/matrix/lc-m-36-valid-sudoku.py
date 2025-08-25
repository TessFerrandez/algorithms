from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [[num for num in row if num != '.'] for row in board]
        cols = [[] for _ in range(9)]
        boxes = [[] for _ in range(9)]

        for r, row in enumerate(board):
            for c in range(9):
                ch = row[c]
                if ch == '.':
                    continue
                cols[c].append(row[c])
                boxes[(r // 3) * 3 + c // 3].append(row[c])

        for row in rows:
            if len(set(row)) != len(row):
                return False
        for col in cols:
            if len(set(col)) != len(col):
                return False
        for box in boxes:
            if len(set(box)) != len(box):
                return False
        return True


solution = Solution()
board = [["5","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]
assert solution.isValidSudoku(board)
board = [["8","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]
assert not solution.isValidSudoku(board)
