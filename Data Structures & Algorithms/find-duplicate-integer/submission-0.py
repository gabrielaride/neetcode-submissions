class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        hash_ = {}

        for num in nums:

            if num not in hash_:
                hash_[num] = 1

            else:
                return num

        return 0        