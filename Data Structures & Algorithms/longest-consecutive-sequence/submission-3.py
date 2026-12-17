class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        if not numsSet:
            return 0
        
        start = set()
        for num in numsSet:
            if num-1 not in numsSet:
                start.add(num)
        
        if len(start) == len(numsSet):
            return 1
        count = 1
        for num in start:
            i = 1
            while num+i in numsSet:
                i += 1
            if count < i:
                count = i
        return count