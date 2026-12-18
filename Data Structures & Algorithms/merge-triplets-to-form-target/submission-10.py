class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        merged = [0,0,0]
        for t in triplets:
            for a,b in zip(t, target):
                if a > b:
                    break
            else:
                trip = list(zip(merged, t))
                out = []
                for k in trip:
                    out.append(max(k))
                merged = out
        return merged == target



