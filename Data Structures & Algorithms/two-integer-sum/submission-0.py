class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hash_ = {}

        for idx, n in enumerate(nums):

            compl = target - n

            if compl in hash_.keys():
                return [hash_[compl], idx]
            
            hash_[n] = idx
        