class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map = {}
        for i in range(len(nums)):
            map[nums[i]] = i
        for i in range(len(nums)):
            h = target - nums[i]
            if (h) in map and i != map[h]:
                return [i, map[h]]

if __name__ == "__main__": 
    print(Solution().twoSum([2, 7, 11, 15,], 9))