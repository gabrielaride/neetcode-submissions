class Solution:
    def maxArea(self, heights: List[int]) -> int:

        maximum = float("-inf")
        pointer1 = 0
        pointer2 = len(heights) - 1

        while pointer1 < pointer2:

            qtd = min(heights[pointer1], heights[pointer2]) * (pointer2 - pointer1)

            maximum = max(qtd, maximum)

            if heights[pointer1] < heights[pointer2]:
                pointer1 += 1

            else:
                pointer2 -=1

        return maximum

        
        