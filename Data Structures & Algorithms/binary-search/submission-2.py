class Solution:
    def search(self, nums: List[int], target: int) -> int:
        f, b = 0, len(nums) - 1

        while f<=b:
            m = (b+f)//2

            if nums[m] < target: 
                f = m + 1
            elif nums[m] > target:
                b = m - 1
            else:
                return m
        return -1