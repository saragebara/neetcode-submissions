class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seenR = defaultdict(set)
        seenC = defaultdict(set)
        seenB = defaultdict(set) # theres 9 boxes

        for r in range(len(board)):
            for c in range(len(board[r])):

                if board[r][c] == '.':
                    continue
                
                if board[r][c] in seenR[r]:
                    return False

                if board[r][c] in seenC[c]:
                    return False
                
                # how to know which box you're in?
                # based on row/3 and col/3?
                # say row 5 col 2, ok ya /3
                if board[r][c] in seenB[int(r/3),int(c/3)]:
                    return False
                
                seenR[r].add(board[r][c])
                seenC[c].add(board[r][c])
                seenB[int(r/3),int(c/3)].add(board[r][c])

        return True
