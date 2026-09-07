#
# @lc app=leetcode id=9 lang=python
#
# [9] Palindrome Number
#

# @lc code=start
class Solution(object):
    def isPalindrome(self, x):
        #git
        n=x
        sumR =0
        while(n>0):
            last = n%10
            sumR = sumR*10+last
            n = n//10
        if sumR == x:
            return True
        return False
        
# @lc code=end

