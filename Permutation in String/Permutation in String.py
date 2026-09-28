#
# @lc app=leetcode id=567 lang=python
#
# [567] Permutation in String
#

# @lc code=start
from collections import Counter
class Solution(object):
    def checkInclusion(self, s1, s2):
        n = len(s1)
        m = len(s2)
        if m<n:
            return False
        table1 = Counter(s1)
        table2 = Counter(s2[:n])
        if table1==table2:
            return True
        for i in range(0,m-n):
            if table2[s2[i]] ==1:
                del table2[s2[i]]
            else:
                table2[s2[i]]-=1
            table2[s2[i+n]]+=1
            if table1==table2:
                return True
        return False
        

        
        
# @lc code=end

