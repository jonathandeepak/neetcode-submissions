# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # storedvalues = {}
        # while head:
        #     if head not in storedvalues:
        #         storedvalues[head] = head.val
        #         head = head.next
        #     else:
        #         return True
        # return False
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if fast == slow:
                return True


        return False