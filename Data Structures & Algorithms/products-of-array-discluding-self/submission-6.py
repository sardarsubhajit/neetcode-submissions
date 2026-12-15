class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre, suff, out = [0]*n, [0]*n, []

        for i in range(n):
            pre[i] = 1 if i == 0 else pre[i-1] * nums[i-1]
            
        for i  in range(n-1, -1, -1):
            suff[i] = 1 if i == (len(nums)-1) else suff[i+1] * nums[i+1]
        
        for i in range(n):
            out.append(pre[i]*suff[i])
        return out