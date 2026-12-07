class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = s.lower()
        pointer1 = 0
        pointer2 = len(s) - 1

        while pointer2 > pointer1:

            if s[pointer1].isalnum() == False:
                pointer1 += 1
                continue

            if s[pointer2].isalnum() == False:
                pointer2 -= 1
                continue

            if s[pointer2] != s[pointer1]:
                return False
            
            else:
                pointer2 -= 1
                pointer1 += 1
        
        return True

        