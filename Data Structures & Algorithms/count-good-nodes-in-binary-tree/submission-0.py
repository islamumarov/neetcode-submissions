# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        count = 0
        def dfs(node, max_sf):
            if not node: return
            nonlocal count
            if node.val >= max_sf:
                count +=1
            max_sf = max(node.val, max_sf)
            dfs(node.left, max_sf)
            dfs(node.right,max_sf)

        dfs(root, -100)
        
        return count