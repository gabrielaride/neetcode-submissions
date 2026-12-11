class Solution:
    def maxArea(self, heights: List[int]) -> int:

        maximun = float("-inf")

        pointer1 = 0
        
        while pointer1 < len(heights):
            pointer2 = pointer1 + 1

            while pointer2 < len(heights):
                qtd = min(heights[pointer1], heights[pointer2]) * (pointer2 - pointer1)

                maximun = max(maximun, qtd)

                pointer2 += 1
            
            pointer1 += 1

        return maximun
        