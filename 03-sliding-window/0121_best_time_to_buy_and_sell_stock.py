class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_pri = prices[0]
        max_pro = 0
        for pri in prices:
            if pri < min_pri:
                min_pri = pri
            elif pri - min_pri > max_pro:
                max_pro = pri - min_pri
        return max_pro