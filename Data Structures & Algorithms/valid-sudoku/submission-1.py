class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r, line in enumerate(board): 
            for c, value in enumerate(line):
                if value == ".": 
                    continue
                box_key = (r//3, c//3)
                if value in rows[r] or value in cols[c] or value in boxes[box_key]:
                    return False
                rows[r].add(value)
                cols[c].add(value)
                boxes[box_key].add(value)
        return True           
                
            


