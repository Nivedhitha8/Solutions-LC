class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        e=k%len(nums)
        nums[:]=nums[-e:]+nums[:-e]
        