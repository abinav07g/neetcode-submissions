class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [[] for i in range(9)]
        cols = [[] for i in range(9)]
        boxes = [[] for i in range(9)]

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue

                x = board[i][j]
                b = (i//3)*3 + j//3

                if x in rows[i] or x in cols[j] or x in boxes[b]:
                    return False

                rows[i].append(x)
                cols[j].append(x)
                boxes[b].append(x)

        return True