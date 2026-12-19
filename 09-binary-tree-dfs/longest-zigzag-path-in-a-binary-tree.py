# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from typing import Optional


class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        best = 0

        def dfs(node):
            nonlocal best
            if not node:
                return (-1, -1)
            l = dfs(node.left)
            r = dfs(node.right)
            go_left = l[1] + 1
            go_right = r[0] + 1
            best = max(best, go_left, go_right)
            return (go_left, go_right)

        dfs(root)
        return best
