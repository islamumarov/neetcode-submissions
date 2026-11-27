# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float("-inf")

        def maxPath(node) -> int:
            nonlocal best
            if node is None:
                return 0

            left = 0
            if node.left:
                left = max(maxPath(node.left), left)
            right = 0
            if node.right:
                right = max(maxPath(node.right), right)
            cur = node.val + left + right
            best = max(best, cur)

            return node.val + max(left, right)

        maxPath(root)
        return best