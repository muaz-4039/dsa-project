# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def goodNodes(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        count = 0
        stack = [(root, root.val)]

        while stack:
            node, biggest = stack.pop()

            if node.val >= biggest:
                count += 1
                biggest = node.val

            if node.left:
                stack.append((node.left, biggest))
            if node.right:
                stack.append((node.right, biggest))

        return count