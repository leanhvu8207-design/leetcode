class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for i in nums:
            if i in seen:
                return True
            else:
                seen.add(i)
        return False
if __name__ == "__main__":
    print(Solution().containsDuplicate([1, 2, 3, 1]))