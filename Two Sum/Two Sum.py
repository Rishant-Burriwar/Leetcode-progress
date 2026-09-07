#
# @lc app=leetcode id=1 lang=python
#
# [1] Two Sum
#

# @lc code=start
class Solution(object):
    def twoSum(self, nums, target):
        dict ={}
        for i in range(0,len(nums)):
            tofind = target -  nums[i]
            if tofind in dict:
                return [i,dict[tofind]]
            else:
                dict[nums[i]] = i
        
# @lc code=end

