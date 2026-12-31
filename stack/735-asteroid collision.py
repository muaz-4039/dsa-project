class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """
        output = []
        b = len(asteroids)
        i = 0
        while i < b:
            a = asteroids[i]
            if not output or output[-1] < 0 or a > 0:
                output.append(a)
                i += 1
            elif output[-1] < abs(a):
                output.pop()
            elif output[-1] == abs(a):
                output.pop()
                i += 1
            else:
                i += 1
        return output