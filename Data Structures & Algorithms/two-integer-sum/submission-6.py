class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hash_ = {}

        for idx, num in enumerate (nums):

            compl = target - num

            if compl in hash_:
                return [idx, hash_[compl]]

            else:
                hash_[compl] = idx