from functools import cache
class Solution:
    def cutRod(self, price: list[int]) -> int:
        @cache
        def fn(n):
            if n == 0:
                return 0
            maxi = float('-inf')
            for i in range(n):
                maxi = max(maxi, price[i] + fn(n - i - 1))
            return maxi 
        
        return fn(len(price))