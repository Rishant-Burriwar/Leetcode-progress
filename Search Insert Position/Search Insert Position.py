#
# @lc app=leetcode id=35 lang=python
#
# [35] Search Insert Position
#

# @lc code=start
class Solution(object):
    def searchInsert(self, nums, target):
        mid=0
        i=0
        j=len(nums)-1

        while i<=j:
            mid= (i+j)//2
            if nums[mid] <target:
                i = mid+1
            elif nums[mid] >target:
                j=mid-1
            else:
                return mid
        return i

        
        
# @lc code=end

