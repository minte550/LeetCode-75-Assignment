# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import defaultdict
from typing import Optional


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        prefix = defaultdict(int)
        prefix[0] = 1

        def dfs(node, cur):
            if not node:
                return 0
            cur += node.val
            count = prefix[cur - targetSum]
            prefix[cur] += 1
            count += dfs(node.left, cur)
            count += dfs(node.right, cur)
            prefix[cur] -= 1
            return count

        return dfs(root, 0)
