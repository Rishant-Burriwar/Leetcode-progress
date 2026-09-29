#
# @lc app=leetcode id=713 lang=python
#
# [713] Subarray Product Less Than K
#

# @lc code=start
class Solution(object):
    def numSubarrayProductLessThanK(self, nums, k):
        i=0
        j=0
        n=len(nums)
        count =0
        product =1
        while j<n:
            product *=nums[j]
            while i <=j and product >=k:
                product //= nums[i]
                i+=1
            count += (j-i+1)
            j+=1
        return count
            

        
        
# @lc code=end

