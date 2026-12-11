class Solution:
    def isValid(self, s: str) -> bool:

        map_ = {")": "(", "]": "[", "}": "{"}
        stack = []

        for char in s:
            
            if char == "(" or char == "[" or char == "{":
                stack.append(char)

            else:
                if map_[char] == stack[-1] and len(stack) > 0:
                    stack.pop()
                
                else:
                    return False
        
        if len(stack) == 0:
            return True
        
        return False


        