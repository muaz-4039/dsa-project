class Solution(object):
    def moveZeroes(self, nums):
        i = 0
        checked = 0
        while checked < len(nums):
            if nums[i] == 0:
                nums.append(nums.pop(i))   
            else:
                i += 1
            checked += 1

nums = [0, 0,1]
Solution().moveZeroes(nums)
print(nums)  