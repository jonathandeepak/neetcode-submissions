# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        head_pointer, tail_pointer = head, None
        while head_pointer:
            temp = head_pointer.next
            head_pointer.next = tail_pointer
            tail_pointer = head_pointer

            head_pointer = temp
        return tail_pointer

