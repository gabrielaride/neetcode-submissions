class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        hash_ = {}

        for char in s:

            if char not in hash_:
                hash_[char] = 1
            
            else:
                hash_[char] += 1
        
        for chart in t:

            if chart not in hash_:
                return False

            else:
                hash_[chart] -= 1

                if hash_[chart] < 0:
                    return False
        
        return True

        

        
        