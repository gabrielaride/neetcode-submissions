class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        longest = 0
        pointer = 0
        counter = 0
        stack = []

        while pointer < len(s):

        

            if s[pointer] not in stack:
                stack.append(s[pointer])
                counter += 1
            
            else:
                longest = max(longest, counter)
                counter = 0
                stack = []
                stack.append(s[pointer])
                counter = 1

            pointer += 1
        
        return longest

        