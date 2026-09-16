#
# @lc app=leetcode id=18 lang=python
#
# [18] 4Sum
#

# @lc code=start
class Solution(object):
    def fourSum(self, nums, target):
        i=0
        res =[]
        table ={}
        nums.sort()
        n = len(nums)
        while i<n:
            j=i+1
            while j<n:
                remain = target-nums[i]-nums[j]
                m=j+1
                k=n-1
                while m<k:
                    if nums[m]+nums[k] >remain:
                        k-=1
                    elif nums[m]+nums[k] < remain:
                        m+=1
                    else:
                        if [nums[i],nums[j],nums[m],nums[k]] not in res:
                            res.append([nums[i],nums[j],nums[m],nums[k]])
                        m+=1
                        k-=1
                j+=1
            i+=1
        return res     
# @lc code=end

