class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minimum = prices[0]
        maximum = prices[0]
        profit = 0
        for i in range(len(prices)):
            if prices[i] < minimum:
                minimum = prices[i]
                maximum = minimum
            if prices[i] > maximum:
                maximum = prices[i]
                profit = max(profit, maximum - minimum)
        
        return profit