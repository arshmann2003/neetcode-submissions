class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        minBuy = prices[0]

        for i in range(len(prices)):
            sellPrice = prices[i]
            maxProfit = max(sellPrice - minBuy, maxProfit)
            minBuy = min(sellPrice, minBuy)

        return maxProfit
