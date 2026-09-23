#
# @lc app=leetcode id=189 lang=python
#
# [189] Rotate Array
#

# @lc code=start
class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        k %=n
        nums.reverse()
        nums[0:k] = reversed(nums[0:k])
        nums[k:n] = reversed(nums[k:n])

        
# @lc code=end

