#
# @lc app=leetcode id=242 lang=python
#
# [242] Valid Anagram
#

# @lc code=start
from collections import Counter
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        table = Counter(s)
        for char in t:
            if char not in table:
                return False
            else:
                if table[char] == 0:
                    return False
                table[char] -= 1
        return True

        

        
        
# @lc code=end

