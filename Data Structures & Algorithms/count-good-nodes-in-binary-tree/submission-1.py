class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(n, maxval):
            if n is None:
                return 0

            good = 1 if n.val >= maxval else 0
            maxval = max(maxval, n.val)

            return good + dfs(n.left, maxval) + dfs(n.right, maxval)

        return dfs(root, float('-inf'))