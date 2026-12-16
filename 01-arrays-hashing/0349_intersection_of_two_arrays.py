class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        list1 = set(nums1)
        list2 = set(nums2)
        h = []
        for i in (list1):
            if i in list2:
                h.append(i)
        return h