#
# @lc app=leetcode id=349 lang=python
#
# [349] Intersection of Two Arrays
#

# @lc code=start
class Solution(object):
    def intersection(self, nums1, nums2):
        result = []
        table ={}
        for num in nums1:
            if num in table:
                continue
            else:
                table[num] = 0
                if num in nums2:
                    result.append(num)
        return result
        
# @lc code=end

