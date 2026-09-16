#
# @lc app=leetcode id=15 lang=python
#
# [15] 3Sum
#

# @lc code=start
class Solution(object):
    def threeSum(self, nums):
        res =[]
        n = len(nums)
        nums.sort()
        for i in range(0,n):
            j=i+1
            k=n-1
            wantedSum = -(nums[i])
            while j<k:
                calSum = nums[j] +nums[k]
                if calSum < wantedSum:
                    j+=1
                elif calSum>wantedSum:
                    k-=1
                else:
                    if [nums[i],nums[j],nums[k]] in res:
                        j+=1
                        k-=1
                    else:
                        res.append([nums[i],nums[j],nums[k]])
                        j+=1
                        k-=1
        return res
        
# @lc code=end

