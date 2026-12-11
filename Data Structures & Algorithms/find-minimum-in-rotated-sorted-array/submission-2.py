class Solution:
    def findMin(self, nums: List[int]) -> int:

        pointer1 = 0
        pointer2 = len(nums) - 1

        while pointer2 > pointer1:

            middle = (pointer1 + pointer2) // 2

            if nums[pointer1] < nums[pointer2]:
                pointer2 = middle - 1
            
            elif nums[pointer1] > nums[pointer2]:
                pointer1 = middle + 1
        
        if nums[pointer2] < nums[pointer1]:
            return nums[pointer2]
        else:
            return nums[pointer1]

        