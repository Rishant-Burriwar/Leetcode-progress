#
# @lc app=leetcode id=3 lang=python
#
# [3] Longest Substring Without Repeating Characters
#

# @lc code=start
class Solution(object):
    def lengthOfLongestSubstring(self, s):
        freq ={}
        i=0
        j=0
        n=len(s)
        maxlength =0
        while j<n:
            freq[s[j]] = freq.get(s[j],0)+1
            if len(freq)!=j-i+1:
                maxlength = max(maxlength,j-i)
                freq[s[i]]-=1
                if freq[s[i]]==0:
                    del freq[s[i]]
                i+=1
            maxlength = j-i+1
            j+=1
        return maxlength        
        
# @lc code=end

