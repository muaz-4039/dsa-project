# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        values = []
        node = head
        while node:
            values.append(node.val)
            node = node.next

        left = 0
        right = len(values) - 1
        best = 0

        while left < right:
            total = values[left] + values[right]
            if total > best:
                best = total
            left += 1
            right -= 1

        return best