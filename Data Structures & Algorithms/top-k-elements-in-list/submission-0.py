
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        hash_ = {}
        ans = []

        for i, num in enumerate(nums):

            if num not in hash_:
                hash_[num] = [i]
            
            else:
                hash_[num].append(i)
        
        hash_order = dict(sorted(hash_.items(), key = lambda item: len(item[1]), reverse = True))
        frequents = list(hash_order.keys())

        for i in range (k):
            ans.append(frequents[i])

        return ans
            
    

        