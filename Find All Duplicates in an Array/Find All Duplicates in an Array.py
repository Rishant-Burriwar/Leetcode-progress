#
# @lc app=leetcode id=442 lang=python
#
# [442] Find All Duplicates in an Array
#

# @lc code=start
class Solution(object):
    def findDuplicates(self, nums):
        nums.sort()
        res = []
        i =0
        j =i+1
        n = len(nums)
        while j<n:
            if nums[i] == nums[j]:
                res.append(nums[i])
                i+=2
                j+=2
            else:
                i+=1
                j+=1
        return res
        
# @lc code=end

