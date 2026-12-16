class Solution:
    def findMin(self, nums: List[int]) -> int:
        m = nums[0]
        l, u = 0, len(nums) - 1

        while l<=u: 
            if nums[l] < nums[u]:
                m = min(m, nums[l])
                break
            
            k = (l+u)//2
            m = min(m, nums[k])

            if nums[k] >= nums[l]: 
                l = k + 1
            else:
                u = k - 1
        return m

