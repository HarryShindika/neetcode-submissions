# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        # DFS / BFS

        print(p)
        def dfs(n,lowest):

            if n is None:
                return lowest

            elif n.left and p.val < n.val and q.val < n.val:

                return dfs(n.left,lowest)

            elif n.right and p.val > n.val and q.val > n.val:

                return dfs(n.right,lowest)

            else:
                return n

        return dfs(root,root)


                
                



        
