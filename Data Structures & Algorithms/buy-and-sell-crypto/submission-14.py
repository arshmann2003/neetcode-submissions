class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        minBuy = prices[0]
        for sellPrice in prices:
            profit = sellPrice - minBuy
            maxP = max(maxP, profit)
            minBuy = min(sellPrice, minBuy)
        return maxP
    