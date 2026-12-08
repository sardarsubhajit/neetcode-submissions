from collections import Counter

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = dict(Counter(nums))
        print(freq)
        return max(freq.items(), key=lambda x: x[1])[0]