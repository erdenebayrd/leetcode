class Solution:
    def placeWordInCrossword(self, board: list[list[str]], word: str) -> bool:
        
        rows = len(board)
        cols = len(board[0])

        def can_edge(row: int, col: int) -> bool:
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return True
            return board[row][col] == '#'

        def can_horizontal(row: int, word: str) -> bool:
            col = 0
            n = len(word)
            while col + n - 1 < cols:
                if can_edge(row, col - 1) and can_edge(row, col + n):
                    for i in range(n):
                        if board[row][col + i] != ' ' and board[row][col + i] != word[i]:
                            break
                    else:
                        return True
                    col = col + n + 1
                else:
                    col += 1
            return False

        def can_vertical(col: int, word: str) -> bool:
            row = 0
            n = len(word)
            while row + n - 1 < rows:
                if can_edge(row - 1, col) and can_edge(row + n, col):
                    for i in range(n):
                        if board[row + i][col] != ' ' and board[row + i][col] != word[i]:
                            break
                    else:
                        return True
                    row = row + n + 1
                else:
                    row += 1
            return False

        for row in range(rows):
            if can_horizontal(row, word) or can_horizontal(row, word[::-1]):
                return True
        
        for col in range(cols):
            if can_vertical(col, word) or can_vertical(col, word[::-1]):
                return True
        return False