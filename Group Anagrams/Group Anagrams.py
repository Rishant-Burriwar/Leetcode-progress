#
# @lc app=leetcode id=49 lang=python
#
# [49] Group Anagrams
#

# @lc code=start
class Solution(object):
    def groupAnagrams(self, s):
        table ={}
        for word in s:
            new = str(sorted(word))
            if new in table:
                table[new].append(word)
            else:
                table[new] =[word]
        return list(table.values()) 
        
# @lc code=end

