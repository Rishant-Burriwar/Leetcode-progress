#
# @lc app=leetcode id=54 lang=python
#
# [54] Spiral Matrix
#

# @lc code=start
class Solution(object):
    def spiralOrder(self, matrix):
        n = len(matrix[0])
        m = len(matrix)
        left = 0
        top =0
        right = n-1
        bottom = m-1
        res =[]
        while(top <= bottom and left <= right):
            for i in range(left,right+1):
                res.append(matrix[top][i])
            top +=1
            for i in range(top,bottom+1):
                res.append(matrix[i][right])
            right -=1

            if top <=bottom:
                for i in range(right,left-1,-1):
                    res.append(matrix[bottom][i])
                bottom -=1
            
            if left<=right:
                for i in range(bottom,top-1,-1):
                    res.append(matrix[i][left])
                left +=1
        return res
        
# @lc code=end

