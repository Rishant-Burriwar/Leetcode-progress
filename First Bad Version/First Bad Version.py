#
# @lc app=leetcode id=278 lang=python
#
# [278] First Bad Version
#

# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        i=0
        j=n-1
        mid=0
        while i<=j:
            mid = (i+j)/2
            if isBadVersion(mid):
                j=mid-1
            else:
                i =mid+1
        return i   
        
# @lc code=end

