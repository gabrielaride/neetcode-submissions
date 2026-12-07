class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:

        hash_ = [[] for _ in range (len(nums))]

        for num in nums:

            hash_[num - 1] = [True]

        ans = []

        for idx, arrs in enumerate(hash_):

            if len(arrs) == 0:
                ans.append(idx + 1)
        
        return ans