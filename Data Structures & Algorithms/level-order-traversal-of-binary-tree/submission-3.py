# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        queue = deque([root])
        res = []
        while queue:
            level = len(queue)
            level_nodes = []
            for _ in range(level):
                node = queue.popleft()
                if not node: continue
                level_nodes.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if level_nodes:
                res.append(level_nodes)
        
        return res
