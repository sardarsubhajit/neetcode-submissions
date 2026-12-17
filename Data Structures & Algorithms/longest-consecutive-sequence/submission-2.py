class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest_seq = 0

        for num in nums:
            if num-1 not in numSet:
                curr_seq = 1
                while (num+curr_seq) in numSet:
                    curr_seq += 1
                longest_seq = max(curr_seq, longest_seq)
        return longest_seq