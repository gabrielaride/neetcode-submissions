class Solution:
    def findMin(self, nums: List[int]) -> int:

        pointer1 = 0
        pointer2 = len(nums) - 1

        while pointer2 > pointer1:

            middle = (pointer1 + pointer2) // 2

            if nums[pointer1] < nums[pointer2]:
                pointer2 = middle
            
            elif nums[pointer1] > nums[pointer2]:
                pointer1 = middle
        
        return nums[pointer2]

        