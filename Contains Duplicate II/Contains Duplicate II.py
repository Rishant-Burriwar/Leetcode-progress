#
# @lc app=leetcode id=219 lang=python
#
# [219] Contains Duplicate II
#

# @lc code=start
class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        table ={}
        n = len(nums)
        for i in range(0,n):
            if nums[i] not in table:
                table[nums[i]] = i
            else:
                if abs(i - table[nums[i]])<=k:
                    return True
                else:
                    table[nums[i]] = i
        return False
        
# @lc code=end

