#
# @lc app=leetcode id=424 lang=python
#
# [424] Longest Repeating Character Replacement
#

# @lc code=start
class Solution(object):
    def characterReplacement(self, s, k):
        i=0
        j=0
        n = len(s)
        freq ={}
        count=maxcount=0
        while j<n:
            freq[s[j]] = freq.get(s[j],0)+1
            count+=1
            while (j-i+1)-max(freq.values()) > k:
                freq[s[i]]-=1
                count-=1
                if freq[s[i]]==0:
                    del freq[s[i]]
                i+=1
            maxcount = max(count,maxcount)
            j+=1
        return maxcount


        
        
# @lc code=end

