class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_prof = 0
        pointer1 = 0
        pointer2 = 1

        while pointer2 < len(prices):

            if prices[pointer2] < prices[pointer1]:
                pointer1 = pointer2
                pointer2 = pointer1 + 1
            
            else:
                prof = prices[pointer2] - prices[pointer1]
                max_prof = max(prof, max_prof)
                pointer2 += 1

        return max_prof
            
            


            
            
            
            
            

        