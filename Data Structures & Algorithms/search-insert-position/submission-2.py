class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:

        if target > nums[-1]:
            return len(nums)
        
        elif target < nums[0] or len(nums) <= 1:
            return 0

        def search (nums, target):

            pointer1 = 0
            pointer2 = len(nums)

            while pointer2 >= pointer1:

                middle = (pointer2 + pointer1) // 2

                if nums[middle] > target and nums[middle - 1] < target:
                    return middle
                
                elif nums[middle] == target:
                    return middle

                elif nums[middle] < target:
                    pointer1 = middle

                elif nums[middle] > target:
                    pointer2 = middle
        
        return search(nums, target)


        