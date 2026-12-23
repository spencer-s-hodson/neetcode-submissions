class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        
        """
        bestProfit = 0

        for i in range(len(prices)):
            bestProfit = max(bestProfit, max(prices[i:]) - prices[i])
            print(bestProfit)
            i += 1

        return bestProfit

        
        