class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        counter = 0
        passer = head

        while passer:
            passer = passer.next
            counter += 1

        removable = counter - n

        if removable == 0:
            return head.next

        rem = head

        while removable > 1:
            rem = rem.next
            removable -= 1

        rem.next = rem.next.next

        return head