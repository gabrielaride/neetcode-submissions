class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:

        hash_ = {}

        for i in range (len(arr)):

            if arr[i] not in hash_:
                hash_[arr[i]] = 1
            else:
                hash_[arr[i]] += 1

        bkts = [[]for _ in range (len(arr))]

        for strs, qtd in hash_.items():

            bkts[qtd].append(strs)
        
        print(bkts)

        if k > len(bkts[1]):
            return ""

        return bkts[1][k-1]



        