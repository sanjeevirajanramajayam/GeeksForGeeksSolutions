class Solution:
    def minDifference(self, arr: list[int]) -> int:
        target = sum(arr) // 2
        dp = [[False for i in range(target + 1)] for j in range(len(arr))] 
        # print(dp)
        
        for i in range(len(arr)):
            dp[i][0] = True 
        
        for j in range(target + 1):
            if j == arr[0]:
                dp[0][j] = True
        
        for i in range(1, len(arr)):
            for j in range(target, 0, -1):
                if arr[i] <= j and dp[i - 1][j - arr[i]]:
                    dp[i][j] = True 
                else:
                    dp[i][j] = dp[i - 1][j]
        
        # return dp[len(arr) - 1][sum(arr) // 2]
        ans = float('inf')
        for j in range(target + 1):
            if dp[len(arr) - 1][j] == True:
                ans = min(ans, abs(j - (sum(arr) - j)))
                
        return ans