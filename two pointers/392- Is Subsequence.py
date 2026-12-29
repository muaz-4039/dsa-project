class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        start = 0
        for char in s:
            pos = t.find(char, start)
            if pos == -1:
                return False
            start = pos + 1   
        return True