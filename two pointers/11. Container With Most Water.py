class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        a = 0
        b= len(height) - 1
        output = 0

        while a< b:
            area = min(height[a], height[b]) * (b - a)
            output = max(output, area)

            if height[a] < height[b]:
                a += 1
            else:
                b-= 1

        return output