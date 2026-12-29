from functools import cache
class Solution:
    def matrixMultiplication(self, arr):
        # code here
        
        @cache
        def fn(i, j):
            if i == j:
                return 0 
            mini = float('inf')
            for k in range(i, j):
                mini = min(mini, arr[i - 1] * arr[k] * arr[j] + fn(k + 1, j) + fn(i, k))
            return mini
        
        return fn(1, len(arr) - 1)