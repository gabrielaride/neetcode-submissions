class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        hash_ = {}
        left = 0
        ans = 0
        max_freq = 0

        for right in range (len(s)):

            char = s[right]
            hash_[char] = hash_.get(char, 0) + 1
            max_freq = max(max_freq, hash_[char])

            while (right - left + 1) - max_freq > k:

                hash_[s[left]] -=1
                left += 1

            ans = max(ans, right - left + 1)
        
        return ans



        