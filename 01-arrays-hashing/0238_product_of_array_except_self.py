class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        answer = []
        if 0 not in nums:
            buoi = 1
            for i in nums:
                buoi *= i
            for i in nums:
                answer.append(buoi//i)
            return answer
        else:
            for i in range(len(nums)):
                if nums[i] != 0:
                    answer.append(0)
                else:
                    k = 1
                    for j in range(len(nums)):
                        if j == i:
                            continue
                        else:
                            k*=nums[j]
                    answer.append(k)
            return answer