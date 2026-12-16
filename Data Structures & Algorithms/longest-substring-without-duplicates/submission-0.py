class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        for i in range(len(s)):
            s2 = set()
            for j in range(i, len(s)): 
                if s[j] in s2: 
                    break
                s2.add(s[j])
            res = max(res, len(s2))
        return res