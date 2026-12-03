# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.step(root)

    def step(self, root):
        if root is None:
            return 0

        return max(self.step(root.left), self.step(root.right)) + 1
