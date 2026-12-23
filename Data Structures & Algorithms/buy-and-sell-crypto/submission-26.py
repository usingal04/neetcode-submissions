class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        maxProf = 0
        minVal = float('inf')

        for price in prices:
            if price < minVal:
                minVal = price
            
            profit = price - minVal

            if profit > maxProf:
                maxProf = profit
        
        return maxProf