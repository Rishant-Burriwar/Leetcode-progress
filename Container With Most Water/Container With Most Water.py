#
# @lc app=leetcode id=11 lang=python
#
# [11] Container With Most Water
#

# @lc code=start
class Solution(object):
    def maxArea(self, nums):
        i = 0
        j = len(nums)-1
        maxP = 0
        while i<j:
            prod = 0
            if nums[i] <= nums[j]:
                prod = nums[i]*(j-i)
                if maxP < prod:
                    maxP = prod
                i+=1
            else:
                prod = nums[j]*(j-i)
                if maxP < prod:
                    maxP = prod
                j-=1
        return maxP
        
# @lc code=end

