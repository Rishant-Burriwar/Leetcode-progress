#
# @lc app=leetcode id=1011 lang=python
#
# [1011] Capacity To Ship Packages Within D Days
#

# @lc code=start
class Solution(object):
    def shipWithinDays(self, weights, days):

        low = max(weights)
        high = sum(weights)

        while low<high:
            mid = (low+high)//2
            count=1
            csum=0
            for weight in weights:
                if(csum+weight>mid):
                    count+=1
                    csum=0
                csum += weight
            
            if count <= days:
                high = mid
            else:
                low = mid+1
        return low
        
        
# @lc code=end

