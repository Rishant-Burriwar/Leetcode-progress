#
# @lc app=leetcode id=344 lang=python
#
# [344] Reverse String
#

# @lc code=start
class Solution(object):
    def reverseString(self, s):
        i =0
        j =len(s) -1
        while i<=j:
            if i!=j:
                s[i] , s[j] = s[j] , s[i]
            i+=1
            j -=1

        
# @lc code=end

