# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(n,low,high):

            if n is None:
                return True

            if n.left:
                if n.val <= n.left.val or n.left.val >= high or n.left.val <= low:
                    return False

            if n.right:
                if n.val >= n.right.val or n.right.val <= low or n.right.val >= high :
                    return False

            return dfs(n.left,low,n.val) and dfs(n.right,n.val,high)

        return dfs(root,float('-inf'),float('inf'))