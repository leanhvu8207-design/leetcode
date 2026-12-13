class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        return nums[len(nums)//2]
if __name__ == "__main__":
    print(Solution().majorityElement([3, 2, 3]))