class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        output=[]
        global largest
        largest = max(candies);
        for i in candies:
                a= extraCandies+i
                if a>=largest:
                    output.append(True)
                else:
                     output.append(False)