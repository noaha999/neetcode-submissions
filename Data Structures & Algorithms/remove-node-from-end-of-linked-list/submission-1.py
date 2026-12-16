# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        set = []
        curr = head
        while curr: 
            set.append(curr)
            curr = curr.next
     
        cur = head
        position = 1
        if n == 0: 
            return head.next
        while(cur.next != None and position + n != len(set)):
            cur = cur.next
            position += 1
        if cur.next == None: 
            return head.next
        else: 
            cur.next = cur.next.next

        return head