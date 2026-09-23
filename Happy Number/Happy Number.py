#
# @lc app=leetcode id=202 lang=python
#
# [202] Happy Number
#

# @lc code=start
class Solution(object):
    def isHappy(self, n):
        table = {n:0}
        while True:
            sum =0
            while(n!=0):
                digit = n%10
                sum = digit**2+sum
                n = n/10
            if sum ==1:
                return True
            else:
                n = sum
                if sum in table:
                    break
                else:
                    table[sum]=0
        return False      
        
        
# @lc code=end

