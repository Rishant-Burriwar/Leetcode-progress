#
# @lc app=leetcode id=14 lang=python
#
# [14] Longest Common Prefix
#

# @lc code=start
class Solution(object):
    def longestCommonPrefix(self, strs):
        base = strs[0]
        result =""
        if "" in strs:
            return ""
        if len(strs) == 1 :
            return strs[0]
        for i in range(0,len(base)):
            for j in range(1,len(strs)):
                word = strs[j]
                if i == len(word) or base[i] != word[i]:
                    return result 
            result = result+base[i]
        return result       
# @lc code=end

