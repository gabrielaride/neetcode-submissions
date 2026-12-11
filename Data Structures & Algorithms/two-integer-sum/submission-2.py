class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        pointer1 = 0
        pointer2 = len(nums) - 1
        nums.sort()

        while pointer2 > pointer1:

            if nums[pointer2] + nums[pointer1] == target:
                return [pointer1, pointer2]
            
            elif nums[pointer2] + nums[pointer1] > target:
                pointer2 -= 1

            elif nums[pointer2] + nums[pointer1] < target:
                pointer1 += 1
            

        