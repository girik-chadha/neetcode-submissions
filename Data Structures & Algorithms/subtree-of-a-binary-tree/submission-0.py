# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        sub1=[]
        sub2=[]
        def inorder(node, lists):
            if not node:
                lists.append(None)
                return lists
            
            inorder(node.left, lists)
            inorder(node.right, lists)
            lists.append(node.val)

            return lists
        if inorder(root,[])==inorder(subRoot, []):
            return True

        if not root:
            return False
        if self.isSubtree(root.left,subRoot):
            return True
        if self.isSubtree(root.right,subRoot):
            return True

        return False
        