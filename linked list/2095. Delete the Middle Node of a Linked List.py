class Solution(object):
    def deleteMiddle(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        length = 0
        node = head
        while node:
            length += 1
            node = node.next

        if length == 1:
            return None

        mid = length // 2

        node = head
        for i in range(mid - 1):
            node = node.next

        node.next = node.next.next
        return head