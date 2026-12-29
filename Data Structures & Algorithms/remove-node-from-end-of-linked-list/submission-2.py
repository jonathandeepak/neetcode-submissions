# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        '''
        target = length of list - n
        curr = head
        prev = None
        length = 0
        counter = 0
        while curr:
            
            curr = curr.next
            length += 1
        curr = head
        while counter < target
            prev = curr
            curr = curr.next
            counter +=1

        prev.next = curr.next
        curr.next = None
        return head


        '''
        # length = 0
        # counter = 0
        
        # curr = head
        # prev = None
        # while curr:
        #     curr = curr.next
        #     length += 1
        # curr = head
        # target = length - n
        # while counter < target :
        #     prev = curr
        #     curr = curr.next
        #     counter +=1
        
        # prev.next = curr.next
        # curr.next = None
        # return head

        dummy = ListNode(0,head)
        left = dummy
        right = head
        while n > 0:
            right = right.next
            n -= 1
        while right:
            left = left.next
            right = right.next
        
        left.next = left.next.next
        return dummy.next
