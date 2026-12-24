class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 1
        now = 0
        while i < len(nums):
            if nums[i] == nums[now]:
                i += 1
            else:
                nums[now + 1] = nums[i]
                now += 1
        return now+1
