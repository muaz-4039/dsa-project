class Solution(object):
    def maxOperations(self, nums, k):             
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        seen = {}                          
        count = 0
        for num in nums:
            need = k - num
            if seen.get(need, 0) > 0:      
                count += 1
                seen[need] -= 1           
            else:
                seen[num] = seen.get(num, 0) + 1
        return count

nums = [3, 1, 3, 4, 3]                            
k = 6
print(Solution().maxOperations(nums, k))          