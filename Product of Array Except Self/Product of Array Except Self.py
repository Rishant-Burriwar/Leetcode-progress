#
# @lc app=leetcode id=238 lang=python
#
# [238] Product of Array Except Self
#

# @lc code=start
class Solution(object):
    def productExceptSelf(self, nums):
        n =len(nums)
        ans =[]
        prod =1
        for i in range(0,n):
            ans.append(prod)
            prod*=nums[i]
        prod =1
        for i in range(n-1,-1,-1):
            ans[i] *= prod
            prod*=nums[i]
        return ans
              
# @lc code=end

