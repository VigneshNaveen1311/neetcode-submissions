class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for _ in range(len(nums))]
        count = Counter(nums)
        for n,c in count.items():
            bucket[c-1].append(n)
        res = []
        for b in reversed(bucket):
            if not b:
                continue
            
            for n in b:
                res.append(n)
                if len(res) == k:
                    return res
        return res

