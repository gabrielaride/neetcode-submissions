class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:

        nums.sort()

        def two_sum(nums, target):

            pointer1 = 0
            pointer2 = len(nums) - 1
            ans = []

            while pointer2 >= pointer1:

                sum_ = nums[pointer1] + nums[pointer2]

                if sum_ == target:
                    ans.append([nums[pointer1], nums[pointer2]])
                    pointer2 -= 1
                    pointer1 += 1

                    while pointer2 >= pointer1 and nums[pointer2] == nums[pointer2 + 1]:
                        pointer2 -= 1
                    
                    while pointer1 <= pointer2 and nums[pointer1] == nums[pointer1 - 1]:
                        pointer1 += 1

                elif sum_ > target:
                    pointer2 -= 1

                elif sum_ < target:
                    pointer1 += 1
            
            return ans
        
        
        def ksum (nums, target, k):

            res = []

            if k == 2:
                return two_sum(nums, target)

            for i in range (len(nums) - k + 1):

                if i > 0 and nums[i] == nums[i-1]:
                    continue

                current = nums[i]
                subsets = ksum(nums[i+1:], target - current, k - 1)
            
                for sub in subsets:
                    res.append([current] + sub)
            
            return res


        return ksum(nums, target, 4)

            




                    
                    
                    

        