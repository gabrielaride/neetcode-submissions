class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        ans = [None for _ in range (len(arr))]


        bigger = float("-inf")

        for i in range (len(arr) - 2, -1, -1):

            bigger = max(bigger, arr[i + 1])
            ans[i] = bigger

        ans[-1] = -1
    
                
        
        return ans

            
            



        