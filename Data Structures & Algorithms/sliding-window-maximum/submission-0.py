class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        stack = []
        pointer1 = 0
        pointer2 = k - 1
        ans = []
        max_ = max(nums[:k])

        while pointer2 < len(nums):

            if nums[pointer2] <= max_:
                ans.append(max_)
            
            else:
                ans.append(nums[pointer2])
                max_ = nums[pointer2]
            
            pointer1 += 1
            pointer2 += 1
        
        return ans



        