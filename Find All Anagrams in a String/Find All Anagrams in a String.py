#
# @lc app=leetcode id=438 lang=python
#
# [438] Find All Anagrams in a String
#

# @lc code=start
from collections import Counter
class Solution(object):
    def findAnagrams(self, s, p):
        n = len(s)
        m = len(p)
        if n<m:
            return []
        table = Counter(p)
        count = Counter(s[:m])
        result = []
        if table ==count:
            result.append(0)
        i=0
        j=m
        while j<n:
            count[s[i]]-=1
            if count[s[i]]==0:
                del count[s[i]]
            i+=1
            count[s[j]] +=1
            if count[s[j]]==0:
                del count[s[j]]

            if count==table:
                result.append(i)
            j+=1
        return result

        


        
        
# @lc code=end

