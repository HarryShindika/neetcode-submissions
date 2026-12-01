# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(n,maxval):

            nonlocal count

            if n is None:
                return

            if n.val >= maxval:
                count += 1

            maxval = max(maxval,n.val)

            dfs(n.left,maxval)
            dfs(n.right,maxval)

        count = 0

        dfs(root,root.val)

        return count
        