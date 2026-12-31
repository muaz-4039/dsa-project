class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        unique=set(arr)

        for i in unique:
            for j in unique:
                if i!=j and arr.count(i)==arr.count(j):
                    return False

        return True