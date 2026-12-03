# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        len_curr = head
        tot = 0;
        while len_curr:
            tot += 1
            len_curr = len_curr.next

        loop = tot // k
        group_prev = dummy

        while loop > 0:
            curr_k = k
            curr = group_prev.next
            first, prev = curr, None

            while curr_k > 0 and curr:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp

                curr_k -= 1
        
            group_prev.next = prev
            first.next = curr
            group_prev = first
            loop -= 1

        return dummy.next


