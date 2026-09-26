#
# @lc app=leetcode id=383 lang=python
#
# [383] Ransom Note
#

# @lc code=start
from collections import Counter
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        table = Counter(magazine)
        for char in ransomNote:
            if char not in table:
                return False
            else:
                if table[char] <= 0:
                    return False
                else:
                    table[char] -=1
        return True
            
            
            


        
# @lc code=end

