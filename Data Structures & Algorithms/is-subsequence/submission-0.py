class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        if s == t:
            return True

        stack = []
        j = 0

        for i in range (len(t)):

            if j >= len(s):
                break

            if t[i] == s[j]:
                stack.append(t[i])
                j += 1
        
        res = "".join(stack)

        return res == s





        