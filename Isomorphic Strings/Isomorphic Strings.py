#
# @lc app=leetcode id=205 lang=python
#
# [205] Isomorphic Strings
#

# @lc code=start
class Solution(object):
    def isIsomorphic(self, s, t):
        table ={}
        n = len(s)
        for i in range (0,n):
            if s[i] in table:
                if table[s[i]] != t[i]:
                    return False
            else:
                if t[i] in table.values():
                    return False
                table[s[i]] = t[i]
        return True
        
        
# @lc code=end

