# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        def bfs(node):
            queue = deque()
            l1=[]
            if node:
                queue.append(node)
            while queue:
                l2 = []
                for i in range(len(queue)):
                    curr = queue.popleft()
                    l2.append(curr.val)
                    if curr.left:
                        queue.append(curr.left)
                    if curr.right:
                        queue.append(curr.right)
                l1.append(l2[-1])
            return l1
        
        return bfs(root)