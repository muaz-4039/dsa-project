class Solution(object):
    def closeStrings(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: bool
        """
        word1=word1.lower()
        word2=word2.lower()
        if len(word1) != len(word2):
            return False
        count1 = {}
        count2 = {}
        for c in word1:
            count1[c] = count1.get(c, 0) + 1
        for c in word2:
            count2[c] = count2.get(c, 0) + 1
        if set(count1.keys()) != set(count2.keys()):
            return False
        if sorted(count1.values()) != sorted(count2.values()):
            return False
        return True