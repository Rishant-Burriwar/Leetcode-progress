#
# @lc app=leetcode id=217 lang=python
#
# [217] Contains Duplicate
#

# @lc code=start
class Solution(object):
    def containsDuplicate(self, nums):
        if len(nums) == 0 or len(nums) == 1:
            return False
        dict = {}
        n = len(nums)
        for i in range(0,n):
            if nums[i] in dict:
                return True
            else:
                dict[nums[i]] = i
        return False


        
        
# @lc code=end

