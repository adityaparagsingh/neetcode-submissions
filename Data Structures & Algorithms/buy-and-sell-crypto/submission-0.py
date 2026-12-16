class Solution:
    def maxProfit(self, nums: list[int]) -> int:
        max_profit = float('-inf')
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                profit = nums[j]- nums[i]
                if profit > 0:
                    max_profit= max(max_profit,profit)
        return max_profit if max_profit > float('-inf') else 0