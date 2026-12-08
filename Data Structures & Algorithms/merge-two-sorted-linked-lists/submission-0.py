# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode()                # fake starter
        tail = dummy                      # end of merged list
        while list1 and list2:            # both have nodes left
            if list1.val <= list2.val:    # 1 <= 1: take from list1 (keeps it stable)
                tail.next = list1
                list1 = list1.next
            else:                         # 2 > 1: take from list2
                tail.next = list2
                list2 = list2.next
            tail = tail.next              # move tail to the node just added
        tail.next = list1 or list2        # attach the leftover (already sorted)
        return dummy.next                 # skip the fake starter
        