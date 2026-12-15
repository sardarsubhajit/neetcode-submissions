class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zero_count = 1, 0
        for num in nums:
            if not num:
                zero_count += 1
            else:
                prod *= num
        
        if zero_count > 1:
            return [0]*len(nums)

        out = [0]*len(nums)
        for indx, num in enumerate(nums):
            if zero_count:
                if not num:
                    out[indx] = prod
                    return out
            else:
                out[indx] = prod // num
        return out