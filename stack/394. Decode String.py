class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        current = ""
        num = 0

        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == "[":
                stack.append((current, num))    # save what we had
                current = ""
                num = 0
            elif ch == "]":
                previous, times = stack.pop()
                current = previous + current * times
            else:
                current += ch

        return current