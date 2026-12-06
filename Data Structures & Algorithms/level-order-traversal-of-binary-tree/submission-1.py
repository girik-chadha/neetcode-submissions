# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        def bfs(node,l1):
            queue = deque()
            if node:
                queue.append(node)
            l1=[]
            while queue:
                l2=[]
                for i in range(len(queue)):
                    curr = queue.popleft()
                    l2.append(curr.val)
                    if curr.left:
                        queue.append(curr.left)
                    if curr.right:
                        queue.append(curr.right)
                l1.append(l2)
            
            return l1

        return bfs(root,[])