class Solution:
    def dailyTemperatures(self, t: List[int]) -> List[int]:
        stack = []
        for i in range(len(t)):
            k = i + 1
            for j in range(i+1, len(t)):
                if t[j] > t[i]: 
                    t2 = j - i 
                    stack.append(t2)
                    break 
                k += 1
            if k == len(t):
                stack.append(0)   
        return stack 
