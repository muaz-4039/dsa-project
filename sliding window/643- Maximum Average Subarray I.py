class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        sum=0
        for i in range(k):
            sum+=nums[i]
        best = sum
        for i in range(k, len(nums)):
            sum += nums[i] - nums[i - k]      
            if sum > best:
                best = sum

        return float(best) / k