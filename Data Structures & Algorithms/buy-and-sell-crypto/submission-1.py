class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        currentMax = 0
        minPrice = prices[0]

        for price in prices:
            minPrice = min(minPrice, price)
            currentMax = max(currentMax, price - minPrice)

        return currentMax