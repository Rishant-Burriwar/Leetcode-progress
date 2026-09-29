#
# @lc app=leetcode id=704 lang=python
#
# [704] Binary Search
#

# @lc code=start
class Solution(object):
    def search(self, nums, target):
        n = len(nums)
        low =0
        high =n-1
        while(low<=high):
            mid = (low+high)//2
            if nums[mid]==target:
                return mid
            elif nums[mid] <target:
                low = mid+1
            else:
                high = mid-1
        return -1
        
        
# @lc code=end

