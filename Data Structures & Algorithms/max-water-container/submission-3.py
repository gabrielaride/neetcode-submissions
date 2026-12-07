class Solution:
    def maxArea(self, heights: List[int]) -> int:

        pointer1 = 0
        pointer2 = len(heights) - 1
        max_ = float("-inf")


        while pointer1 < pointer2:

            mx = min(heights[pointer2], heights[pointer1]) * (pointer2 - pointer1)
            max_ = max(mx, max_)

            if heights[pointer2] > heights[pointer1]:
                pointer1 += 1
            
            else:
                pointer2 -= 1
        
        return max_
            

            


            
            


        