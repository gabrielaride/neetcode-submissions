# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        curr = head
        vals = []

        while curr:
            vals.append(curr.val)
            curr = curr.next

        pointer1 = 0
        pointer2 = len(vals) - 1

        while pointer2 >= pointer1:

            if vals[pointer1] != vals[pointer2]:
                return False
            
            elif vals[pointer1] == vals[pointer2]:
                pointer1 += 1
                pointer2 -= 1
        
        return True



        