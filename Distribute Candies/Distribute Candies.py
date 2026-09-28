#
# @lc app=leetcode id=575 lang=python
#
# [575] Distribute Candies
#

# @lc code=start
class Solution(object):
    def distributeCandies(self, candyType):
        table ={}
        count =0
        n = len(candyType)
        i=0
        while count < n/2 and i <n :
            if candyType[i] not in table:
                table[candyType[i]] =0
                count +=1
                i +=1
            else:
                i+=1
        return count


        
        
# @lc code=end

