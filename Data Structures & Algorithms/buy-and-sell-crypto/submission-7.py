class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        minBuy = prices[0]

        for i in range(1, len(prices)):
            sellPrice = prices[i]
            profit = max(sellPrice - minBuy, profit)
            minBuy = min(sellPrice, minBuy)
        
        return profit

