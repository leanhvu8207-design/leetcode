class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        seen = set(nums)
        return sum(nums)-(sum(nums) - sum(seen))*2