# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        queue = deque([(root, 0)])
        levels = []
        currLevel = []

        while queue:
            node, level = queue.popleft()

            if level > len(levels):
                levels.append(currLevel)
                currLevel = []

            currLevel.append(node.val)

            if node.left:
                queue.append((node.left, level + 1))

            if node.right:
                queue.append((node.right, level + 1))

        levels.append(currLevel)


        return levels
        