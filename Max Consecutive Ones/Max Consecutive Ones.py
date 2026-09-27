#
# @lc app=leetcode id=485 lang=python
#
# [485] Max Consecutive Ones
#

# @lc code=start
class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count =0
        maxcount =0
        i=0
        n = len(nums)
        if n==1 and nums[0] ==1:
            return 1
        while i<n:
            while i<n and nums[i]!=1:
                i+=1
            j=i
            while j<n and nums[j]!=0:
                j+=1
            count = j-i
            maxcount = max(count,maxcount)
            i=j
        return maxcount
        
        
# @lc code=end

