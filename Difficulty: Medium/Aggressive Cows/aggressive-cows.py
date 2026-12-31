class Solution:
    def aggressiveCows(self, arr, k):
        # code here
        arr.sort()
        
        def fn(minDist):
            cows = 1
            last = arr[0]
            for i in range(1, len(arr)):
                dist = arr[i] - last 
                if dist >= minDist:
                    cows += 1
                    last = arr[i]
            return cows 
        # print(fn(8))
        ans = 0
        low = 1
        high = max(arr) - min(arr) + 1
        while low <= high:
            mid = (low + high) // 2
            if fn(mid) >= k:
                low = mid + 1
            else:
                high = mid - 1
        return high