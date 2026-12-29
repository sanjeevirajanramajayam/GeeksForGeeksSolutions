from functools import cache
class Solution:
	def perfectSum(self, arr: list[int], target: int) -> int:
		# code here
		@cache
		def fn(ind, target):
		    if ind == 0:
		        if arr[0] == 0 and target == 0:
		            return 2
		        elif target == 0 or target == arr[0]:
		            return 1
		        else:
		            return 0
		       
		    
		    return fn(ind - 1, target) + fn(ind - 1, target - arr[ind])
		   
	    return fn(len(arr) - 1, target)