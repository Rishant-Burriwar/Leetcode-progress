#
# @lc app=leetcode id=392 lang=python
#
# [392] Is Subsequence
#

# @lc code=start
class Solution(object):
    def isSubsequence(self, s, t):
        m = len(s)
        n = len(t)
        i =0
        j= 0
        while i<m and j<n:
            if s[i] == t[j]:
                i +=1
            j +=1
        if i==m:
            return True
        return False
        
        
# @lc code=end

