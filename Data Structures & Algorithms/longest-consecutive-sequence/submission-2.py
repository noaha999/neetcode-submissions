class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        out = set(nums)
        longest = 0

        for num in out: 
            if num-1 in out:
                continue
            count = 1
            while((num+count) in out):
                count+=1

            longest = max(count, longest)
        
        return longest
        
        
        


    
    

    
    
