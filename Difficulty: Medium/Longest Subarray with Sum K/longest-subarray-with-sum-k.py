class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:  
        hash = {0 : -1}
        ans = 0
        currSum = 0 
        for r in range(len(nums)):
            currSum += nums[r]
            if currSum - k in hash:
                ans = max(ans, r - hash[currSum - k] )
            if currSum not in hash:
                hash[currSum] = r

            # print(hash, ans)
        return ans