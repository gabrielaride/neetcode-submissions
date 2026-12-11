class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        hash_ = {}

        for i in range (len(nums)):

            if nums[i] not in hash_:
                hash_[nums[i]] += 1
            
            else:
                return True
        
        return False
        