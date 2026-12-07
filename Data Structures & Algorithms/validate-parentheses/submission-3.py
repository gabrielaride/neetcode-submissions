class Solution:
    def isValid(self, s: str) -> bool:

        map_ = {")": "(", "]": "[", "}": "{"}
        stack = []

        for char in s:
            
            if char == "(" or char == "[" or char == "{":
                stack.append(char)

            else:
                if not stack:
                    return False

                if map_[char] == stack[-1]:
                    stack.pop()
                
                else:
                    return False
        
        if not stack:
            return True
        
        return False


        