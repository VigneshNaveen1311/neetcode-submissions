class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for _ in range(len(nums))]
        count = Counter(nums)
        for n,c in count.items():
            bucket[c-1].append(n)
        res = []
        for b in reversed(bucket):
            if k == 0:
                return res
            if b == []:
                continue
            else:
                for n in b:
                    res.append(n)
                    k-=1
        return res

