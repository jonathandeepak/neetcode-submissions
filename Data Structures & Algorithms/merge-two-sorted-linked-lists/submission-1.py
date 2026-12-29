# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        '''
        create mergedlist object

        while list 1 and list 2
            comapre list1 and list2 values
            if equal
                add list 1 then list2 to merged list
            if list1 is lower
                add list1 to merged list
                list1.next
                comapre again

            if list2 is lower
                add list2 to merged list
                list2.next
                comapre again

        return merged list
        '''   
        node = ListNode()
        l1 = list1
        l2 = list2
        dummy = node = ListNode()

        while list1 and list2:
            if list1.val < list2.val:
                node.next = list1
                list1 = list1.next
            else:
                node.next = list2
                list2 = list2.next
            node = node.next

        node.next = list1 or list2

        return dummy.next




