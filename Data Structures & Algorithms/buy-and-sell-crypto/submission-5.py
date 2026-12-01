class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10, 1, 5, 6, 7, 1]
        # keep track of the minBuy from previous values, compare currSellPrice - minBuy to check profit

        minBuy = prices[0]
        maxProfit = 0

        for i in range(1, len(prices)):
            sellPrice = prices[i]
            maxProfit = max(sellPrice - minBuy, maxProfit)
            minBuy = min(sellPrice, minBuy)
        
        return maxProfit

            