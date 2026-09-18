#
# @lc app=leetcode id=75 lang=python
#
# [75] Sort Colors
#

# @lc code=start
from collections import Counter
class Solution(object):
    def sortColors(self, nums):
        n = len(nums)
        table = Counter(nums)
        for i in range(0,n):
            x = min(table)
            if table[x] >0:
                nums[i] = x
                table[x] -=1
            if table[x] ==0:
                del table[x]

        
# @lc code=end

