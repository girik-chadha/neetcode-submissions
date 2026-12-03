# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        def bfs(root):
            queue=deque()
            if root:
                queue.append(root)
            L=[]
            while queue:
                L1=[]
                for i in range(len(queue)):
                    curr = queue.popleft()
                    L1.append(curr.val)
                    if curr.left:
                        queue.append(curr.left)
                    
                    if curr.right:
                        queue.append(curr.right)
                    
                L.append(L1)
            
            return L
        
        return bfs(root)