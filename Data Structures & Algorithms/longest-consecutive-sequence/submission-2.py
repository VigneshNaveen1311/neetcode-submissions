class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        temp = set(nums)
        if nums == []:
            return 0
        cons = 1
        for n in nums:
            res = 1
            if n-1 in temp:
                continue
            while n+1 in temp:
                res += 1
                n+=1
            cons = max(res, cons)
        return cons