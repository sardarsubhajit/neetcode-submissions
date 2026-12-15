class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        out, pre, post = [], 1, 1
        for i in range(n):
            if i > 0:
                pre *= nums[i-1]
            out.append(pre)
            
        for i in range(-1, -(n+1), -1):
            if i < -1:
                post *= nums[i+1]
            out[i] *= post
        return out
            