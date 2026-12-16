class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False
        
        ws, wt = {}, {}

        for i in range(len(s)): 
            ws[s[i]] = 1 + ws.get(s[i], 0)
            wt[t[i]] = 1 + wt.get(t[i], 0)
        return ws == wt