# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        maxx = float('-inf')
        goodnodes= 0

        def countnodes(node,maxi):
            nonlocal maxx, goodnodes
            if not node:
                return goodnodes

            if node.val>=maxi:
                goodnodes+=1
            maxi = max(maxi, node.val)

            countnodes(node.left,maxi)
            countnodes(node.right,maxi)

            return goodnodes
        return countnodes(root,maxx)