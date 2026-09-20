#
# @lc app=leetcode id=167 lang=python
#
# [167] Two Sum II - Input Array Is Sorted
#

# @lc code=start
class Solution(object):
    def twoSum(self, nums, target):
        i = 0
        j =len(nums) -1
        while i<j:
            if nums[i] + nums[j] > target:
                j-=1
            elif nums[i] +nums[j] <target:
                i+=1
            else:
                return [i+1,j+1]
        
# @lc code=end

