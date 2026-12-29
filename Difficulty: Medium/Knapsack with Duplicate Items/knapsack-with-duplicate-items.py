from functools import cache
class Solution:
    def knapSack(self, val, wt, capacity):
        # code here
            
        dp = [[0 for j in range(capacity + 1)] for i in range(len(val))]
        for j in range(0, capacity + 1):
            dp[0][j] = (j // wt[0]) * val[0]
        for i in range(1, len(val)):
            for j in range(0, capacity + 1):
                take = float('-inf')
                if j >= wt[i]:
                    take = val[i] + dp[i][j - wt[i]]
                not_take = dp[i - 1][j]
                
                dp[i][j] = max(take, not_take)
        
        return dp[len(val) - 1][capacity]