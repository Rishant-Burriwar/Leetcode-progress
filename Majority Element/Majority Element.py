#
# @lc app=leetcode id=169 lang=python
#
# [169] Majority Element
#

# @lc code=start
class Solution(object):
    def majorityElement(self, nums):
        n = len(nums)
        if n == 1:
            return nums[0]
        dict = {}
        for i in range(0,n):
            if nums[i] not in dict:
                dict[nums[i]] = 1
            else:
                dict[nums[i]] +=1
        return max(dict,key = dict.get)
        
# @lc code=end

