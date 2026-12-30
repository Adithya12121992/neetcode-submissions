# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(min_val, node, max_val):
            if not node:
                return True
            if min_val<node.val<max_val:
                left = dfs(min_val, node.left, node.val)
                right = dfs(node.val, node.right, max_val)
                return left and right
            else:
                return False
        return dfs(-math.inf, root, math.inf)