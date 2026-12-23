class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        l = 1
        r = 0
        max_prof = 0

        while l < len(prices):

            if prices[l] > prices[r]:
                prof =  prices[l] - prices[r]
                max_prof = max(prof, max_prof)

            else:
                r = l

            l += 1

        return max_prof
        