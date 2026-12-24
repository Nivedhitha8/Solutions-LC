class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        sun=0
        for i in range(n):
            sun+=nums[i]
        c=(n*(n+1))//2
        if c==sun:
            return 0
        else:
            return c-sun