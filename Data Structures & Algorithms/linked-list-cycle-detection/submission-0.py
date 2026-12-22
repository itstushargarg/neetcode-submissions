# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        dict = {}
        while head:
            if head in dict:
                return True
            dict[head] = head.val
            head = head.next

        return False
        