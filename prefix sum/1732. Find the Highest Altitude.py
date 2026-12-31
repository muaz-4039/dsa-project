class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        altitude=0
        values=[0]
        for i in gain:
            altitude+=i
            values.append(altitude)
        return max(values)
       
        