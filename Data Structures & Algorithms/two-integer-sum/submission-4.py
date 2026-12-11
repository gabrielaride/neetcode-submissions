class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hash_ = {}

        for num, idx in enumerate (nums):

            compl = target - num

            if compl in hash_:
                return idx, hash_[compl]

            hash_[compl] = idx
            
    