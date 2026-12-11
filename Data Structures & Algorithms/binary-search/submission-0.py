class Solution:
    def search(self, nums: List[int], target: int) -> int:

        pointer1 = 0
        pointer2 = len(nums) - 1

        while pointer2 >= pointer1:

            middle = ((pointer2 + pointer1) // 2) 
            print(pointer1, middle, pointer2)

            if nums[middle] == target:
                return middle
            
            elif nums[middle] > target:
                pointer2 = middle - 1

            elif nums[middle] < target:
                pointer1 = middle + 1
            
        return -1
        