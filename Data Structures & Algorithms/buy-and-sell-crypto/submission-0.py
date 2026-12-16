class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        currentMax = 0
        minPrice = prices[0]

        for price in prices:
            currentMax = max(currentMax, price - minPrice)
            minPrice = min(minPrice, price)

        return currentMax