class Solution:
    def canAttend(self, arr: list[list[int]]) -> bool:
        # code here
        arr.sort(key=lambda x: x[0])
        prev = float('-inf')
        for i in range(len(arr)):
            if arr[i][0] < prev:
                return False 
            prev = arr[i][1]
        return True