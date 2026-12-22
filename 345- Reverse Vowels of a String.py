class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        vowels = {'A','E','I','O','U','a','e','i','o','u'}
        s = list(s)
        i = 0
        length = len(s) - 1

        while i < length:
            while i < length and s[i] not in vowels:
                i += 1
            while i < length and s[length] not in vowels:
                length -= 1
            if i < length:
                s[i], s[length] = s[length], s[i]
                i += 1
                length -= 1

        return ''.join(s)