class Solution(object):
    def removeStars(self, s):
        """
        :type s: str
        :rtype: str
        """
        result = []
        for ch in s:
            if ch == "*":
                result.pop()
            else:
                result.append(ch)
        return "".join(result)