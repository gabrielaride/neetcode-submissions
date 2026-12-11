# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:


        counter = 0
        passer = head

        while passer:
            passer = passer.next
            counter += 1

        removable = counter - n - 1

        if removable <= 0:
            return None
            
        rem = head

        while removable > 0:
            rem = rem.next
            removable -= 1
        
        rem.next = rem.next.next
        return head 
            