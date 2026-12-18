#
# @lc app=leetcode id=191 lang=python
#
# [191] Number of 1 Bits
#

# @lc code=start

def helper(n,i):
        return (n>>i)&1

class Solution(object):
    def hammingWeight(self, n):
        count =0
        for i in range(31):
            if helper(n,i):
                count +=1
        return count
        
        
# @lc code=end

