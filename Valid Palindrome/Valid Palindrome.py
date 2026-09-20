#
# @lc app=leetcode id=125 lang=python
#
# [125] Valid Palindrome
#

# @lc code=start
class Solution(object):
    def isPalindrome(self, s):
        s = s.lower()
        n = len(s)
        if n==1:
            return True
        i =0
        j = n-1
        while i<=j:
            if s[i].isalnum() and s[j].isalnum():
                if s[i] != s[j]:
                    return False
                i +=1
                j -=1
            else:
                if s[i].isalnum() is False:
                    i +=1
                else:
                    j -=1
        return True
        
# @lc code=end

