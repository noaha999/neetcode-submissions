# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        nodes = []
        point = head

        while point: 
            nodes.append(point)
            point = point.next

        i, j = 0, len(nodes) - 1
        while i<j: 
            nodes[i].next = nodes[j]
            i += 1
            if i >= j: # 2 8 4 6 
                break
            nodes[j].next = nodes[i]
            j -= 1
        
        nodes[i].next = None



        