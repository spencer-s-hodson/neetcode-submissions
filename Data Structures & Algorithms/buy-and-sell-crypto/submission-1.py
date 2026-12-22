class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        i = len(prices) - 1

        while i > 0:
            window = prices[:i]
            profit = prices[i] - min(window)

            if profit > best:
                best = profit

            i -= 1

        return best
        