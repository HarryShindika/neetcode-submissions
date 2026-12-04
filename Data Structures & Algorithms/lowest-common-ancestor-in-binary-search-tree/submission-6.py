# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        def dfs(n):

            if p.val < n.val and q.val < n.val:

                return dfs(n.left)

            elif p.val > n.val and q.val > n.val:

                return dfs(n.right)

            else:
                return n

        return dfs(root)


                
                



        
