from functools import cache
class Solution:
    def checkSubsequenceSum(self, arr, k):
        # code here
        
        @cache
        def fn(ind, target):
            if target == 0:
                return True
                
            if ind == 0:
                return arr[ind] == target
                
            if target >= arr[ind] and fn(ind - 1, target - arr[ind]):
                return True 
            
            return fn(ind - 1, target)
        
        return fn(len(arr) - 1,  k)