class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bestProfit = 0

        for i in range(len(prices)):
            bestProfit = max(bestProfit, max(prices[i:]) - prices[i])
            i += 1

        return bestProfit

        
        