class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)
        mid = right
        while right > left:
            mid = left + (right - left)//2
            if target > nums[mid]:
                left = mid + 1
            elif target < nums[mid]:
                right = mid 
            else:
                return mid
        return -1