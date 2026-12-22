# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        res = None
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        if list1.val > list2.val:
            res = list2
            list2 = list2.next
        else:
            res = list1
            list1 = list1.next
        res_final = res
        while not (list1 is None and list2 is None):
            if list1 is None:
                print("hi")
                res.next = list2
                break
            elif list2 is None:
                print("hi1")
                res.next = list1
                break
            if list1.val <= list2.val:
                res.next = list1
                list1 = list1.next
            else:
                res.next = list2
                list2 = list2.next
            res = res.next
        return res_final