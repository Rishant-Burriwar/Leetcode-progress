#
# @lc app=leetcode id=350 lang=python
#
# [350] Intersection of Two Arrays II
#

# @lc code=start
class Solution(object):
    def intersect(self, nums1, nums2):
        table ={}
        res =[]
        for num in nums2:
            if num not in table:
                table[num] =1
            else:
                table[num] +=1
        for num in nums1:
            if num in table and table[num] >=1:
                res.append(num)
                table[num] -=1
        return res
        
# @lc code=end

