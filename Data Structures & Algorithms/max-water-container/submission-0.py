class Solution:
    def maxArea(self, heights: List[int]) -> int:
        m = 0
        for i in range(len(heights)):
            for j in range(i+1, len(heights)):
                if heights[i]*heights[j]*(j-i) > m:
                    m = max(m, min(heights[i], heights[j])*(j-i))
        return m
        