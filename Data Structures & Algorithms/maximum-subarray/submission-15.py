class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        curSum = 0 
        maxSum = float('-inf')

        for num in nums:
            curSum += num

            if curSum > maxSum:
                maxSum = curSum
            
            if curSum < 0:
                curSum = 0
        
        return maxSum