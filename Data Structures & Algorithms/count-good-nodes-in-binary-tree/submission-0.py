# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        q = deque()
        q.append((root, -float('inf')))
        c = 0

        while q: 
            node, maxi = q.popleft()
            if node.val >= maxi: 
                c += 1
            if node.left: 
                q.append((node.left, max(maxi, node.val)))
            if node.right: 
                q.append((node.right, max(maxi, node.val)))
        return c
            
