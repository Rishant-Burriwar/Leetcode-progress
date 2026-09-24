#
# @lc app=leetcode id=209 lang=python
#
# [209] Minimum Size Subarray Sum
#

# @lc code=start
class Solution(object):
    def minSubArrayLen(self, target, nums):
        n = len(nums)
        count =n+1
        j=0
        i=0
        res=0
        while i<n and j<n:
            res+=nums[j]
            if res>= target:
                temp = (j-i)+1
                res -= nums[i]
                res-=nums[j]
                i+=1
                count = min(count,temp)
            else:
                j+=1
        if count >n:
            return 0
        return count

        
        
# @lc code=end

