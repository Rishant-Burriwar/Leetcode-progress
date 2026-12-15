#
# @lc app=leetcode id=875 lang=python
#
# [875] Koko Eating Bananas
#

# @lc code=start
class Solution(object):
    def minEatingSpeed(self, piles, h):
        psum = sum(piles)
        low=1
        high = max(piles)

        while low<high:
            mid = (low+high)//2
            hours = 0
            for i in range(len(piles)):
                hours += (piles[i] + mid - 1) // mid
            if hours>h:
                low = mid+1
            else:
                high=mid
        return low
        
# @lc code=end

