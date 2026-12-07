class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        nums.sort()

        def two_sum(nums, target):

            result = []

            pointer1 = 0
            pointer2 = len(nums) - 1

            while pointer2 > pointer1:

                sum_ = nums[pointer1] + nums[pointer2]

                if sum_ == target:
                    result.append([nums[pointer1], nums[pointer2]])
                    pointer1 += 1
                    pointer2 -= 1

                    while pointer1 < pointer2 and nums[pointer1] == nums[pointer1 - 1]:
                        pointer1 += 1

                    while pointer1 < pointer2 and nums[pointer2] == nums[pointer2 + 1]:
                        pointer2 -= 1
                
                elif sum_ > target:
                    pointer2 -= 1

                elif sum_ < target:
                    pointer1 += 1
            
            return result


        def k_sum (nums, target, k):

            result = []

            if k == 2:
                return two_sum(nums, target)

            for i in range (len(nums) - k + 1):

                if i > 0 and nums[i] == nums[i - 1]:
                    continue

                current = nums[i]

                subsets = k_sum(nums[i + 1:], target - current, k - 1)

                for subset in subsets:
                    result.append([current] + subset)
            
            return result
        
        return k_sum(nums, 0, 3)


        


        