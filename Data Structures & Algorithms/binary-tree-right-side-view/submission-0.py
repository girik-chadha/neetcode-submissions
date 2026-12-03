# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        def bfs(root):
            queue=deque()
            if root:
                queue.append(root)
            l=[]
            while queue:
                l1=[]
                for i in range(len(queue)):
                    curr=queue.popleft()
                    l1.append(curr.val)
                    if curr.left:
                        queue.append(curr.left)
                    if curr.right:
                        queue.append(curr.right)
                l.append(l1[-1])
            return l
        
        return bfs(root)