class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        hash_ = {}
        left = 0
        ans = 0

        for right in range (len(s)):

            if s[right] in hash_:
                left = max(left, hash_[s[right]] + 1)
            
            hash_[s[right]] = right

            ans = max(ans, right - left + 1) 
        
        return ans

        
            



        