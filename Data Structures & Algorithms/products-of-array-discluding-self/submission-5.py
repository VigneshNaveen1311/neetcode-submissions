class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prev, next = [1 for _ in range(len(nums))], [1 for _ in range(len(nums))]
        for i in range(1, len(nums)):
            prev[i] = prev[i-1]*nums[i-1]
        for i in range(len(nums)-2, -1 , -1):
            next[i] = next[i+1]*nums[i+1]
        # print(prev,next)
        for i in range(len(prev)):
            prev[i] = prev[i]*next[i]
        return prev