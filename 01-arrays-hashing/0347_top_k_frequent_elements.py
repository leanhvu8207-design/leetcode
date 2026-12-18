from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        h = {}
        for i in nums:
            h[i] = h.get(i, 0) + 1
        counts = Counter(h)
        result = [i for i, j in counts.most_common(k)]
        return result