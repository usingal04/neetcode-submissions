from bisect import bisect_left
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        LIS = 1
        dp = []
        dp.append(nums[0])

        for i in range(len(nums)):
            if dp[-1] < nums[i]:
                dp.append(nums[i])
                LIS += 1
                continue
            
            idx = bisect_left(dp, nums[i])
            dp[idx] = nums[i]
        
        return LIS