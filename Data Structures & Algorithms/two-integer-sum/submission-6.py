class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        list = []
        for n in range(len(nums)):
            for n2 in range(n+1, len(nums)): 
                if nums[n]+nums[n2] == target:
                    list.append(n)
                    list.append(n2)
        return list