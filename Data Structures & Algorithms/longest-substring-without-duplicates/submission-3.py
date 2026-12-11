class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        longest = 0
        pointer = 0
        stack = []

        while pointer < len(s):

            if s[pointer] not in stack:
                stack.append(s[pointer])
            
            else:
                longest = max(longest, len(stack))
                stack = []
                stack.append(s[pointer])

            pointer += 1
        
        return longest

        