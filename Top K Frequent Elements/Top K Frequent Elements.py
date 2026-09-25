#
# @lc app=leetcode id=347 lang=python
#
# [347] Top K Frequent Elements
#

# @lc code=start
class Solution(object):
    def topKFrequent(self, nums, k):
        table = {}
        temp =[]
        for number in nums:
            if number in table:
                table[number] +=1
            else:
                table[number] =1
        for i in range(0,k):
            freq = max(table,key=table.get)
            temp.append(freq)
            del table[freq]
        return temp
        
# @lc code=end

