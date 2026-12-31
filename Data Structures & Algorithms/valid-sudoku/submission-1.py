class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # # time O(n2) space O(n)
        # size = 9
        # sq = [[]]
        # #check each row, col, and box 
        # for row in board:
        #     row = "".join(row).replace(".", "")
        #     if len(row) != len(set(row)): 
        #         return False
        #     # seen = set()
        #     # for n in row: 
        #     #     if n != '.': 
        #     #         if int(n) in seen: 
        #     #             return False 
        #     #         else: 
        #     #             seen.add(int(n))
        # for c in range(size): 
        #     col = "".join([board[r][c] for r in range(size)]).replace(".", "")
        #     if len(col) != len(set(col)): 
        #         return False
        #     # seen = set()
        #     # for r in range(size): 
        #     #     v = board[r][c]
        #     #     if v != '.': 
        #     #         if int(v) in seen: 
        #     #             return False 
        #     #         else: 
        #     #             seen.add(int(v))
        # for r in range(3): 
        #     for c in range(3): 
        #         sq = "".join(board[3*r][3*c:3*c+3]) + "".join(board[3*r+1][3*c:3*c+3]) + "".join(board[3*r+2][3*c:3*c+3])
        #         sq = sq.replace(".","")
        #         if len(sq) != len(set(sq)): 
        #             return False 
        # return True

        # using one pass
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set) # key is tuple (0-2, 0-2)
        for r in range(9): 
            for c in range(9): 
                v = board[r][c]
                if v == '.': 
                    continue 
                box = (r // 3, c // 3) 
                if v in cols[c] or v in rows[r] or v in boxes[box]: 
                    return False 
                cols[c].add(v)
                rows[r].add(v)
                boxes[box].add(v)
        return True 





        