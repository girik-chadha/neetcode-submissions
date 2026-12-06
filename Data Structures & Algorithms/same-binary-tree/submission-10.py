# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not q and p:
            return False
        if not p and q:
            return False
        if not p and not q:
            return True
        pl=[]
        ql=[]
        def inorder(node, lists):
            if not node:
                lists.append(None)
                return lists
            
            lists.append(node.val)
            inorder(node.left,lists)
            inorder(node.right,lists)

            return lists
        pl1 = inorder(p,pl)
        ql1 = inorder(q,ql)

        if pl1==ql1:
            return True
        else:
            return False