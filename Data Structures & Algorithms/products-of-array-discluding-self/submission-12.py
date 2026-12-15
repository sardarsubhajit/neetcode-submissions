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

        out = []
        for num in nums:
            if zero_count:
                out.append(prod if not num else 0)
            else:
                out.append(prod//num)
        return out