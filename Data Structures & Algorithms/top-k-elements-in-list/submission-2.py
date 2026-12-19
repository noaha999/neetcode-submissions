class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums) == k:
            return nums

        out = []
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, f in Counter(nums).items():
            buckets[f].append(num)
        for i in reversed(buckets):
            if not i: continue 
            for j in i:      
                out.append(j)
                if len(out) == k:
                    return out
    
