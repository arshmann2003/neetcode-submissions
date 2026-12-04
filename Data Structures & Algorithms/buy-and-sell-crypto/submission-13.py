class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        minBuy = prices[0]

        for r in range(1, len(prices)):
            sellPrice = prices[r]
            maxP = max(sellPrice - minBuy, maxP)
            minBuy = min(prices[r], minBuy)

        return maxP

