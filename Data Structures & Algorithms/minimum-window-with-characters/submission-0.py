from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t:
            return ""

        need = Counter(t)
        window = {}
        required = len(need)
        have = 0
        min_len = float("inf")
        start = 0
        left = 0

        for right in range (len(s)):

            char = s[right]

            if char in need:
                window[char] = window.get(char, 0) + 1

                if window[char] == need[char]:
                    have += 1
            
            while required == have:

                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left
                
                left_char = s[left]

                if left_char in need:
                    window[left_char] -= 1

                    if window[left_char] < need[left_char]:
                        have -= 1

                left += 1
        return "" if min_len == float("inf") else s[start:start + min_len]


        