# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    
    def pathSum(self, root, targetSum):
        """
        :type root: Optional[TreeNode]
        :type targetSum: int
        :rtype: int
        """
        if not root:
            return 0

        def count_from(node, remaining):
            if not node:
                return 0
            count = 0
            if node.val == remaining:
                count = 1
            count += count_from(node.left, remaining - node.val)
            count += count_from(node.right, remaining - node.val)
            return count

        return (count_from(root, targetSum)
                + self.pathSum(root.left, targetSum)
                + self.pathSum(root.right, targetSum))