class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        counter = 0
        max_ = float("-inf")

        for i in range (len(nums)):

            print(counter)

            if nums[i] == 1:
                counter += 1
            
            else:
                max_ = max(max_, counter)
                counter = 0
                
        max_ = max(max_, counter)
        
        return max_

                


        