# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root: return None

        def dfs(node, isHead):
            if not node: return 
            temp1 = node.left
            temp2 = node.right

            node.left = temp2
            node.right = temp1

            dfs(node.left, False)
            dfs(node.right, False)

            if isHead:
                return node

        return dfs(root, True)
        