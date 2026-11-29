class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return None
        
        res = ''
        min_word = min(strs, key=lambda x: len(x))
        for i, char in enumerate(min_word):
            res += min_word[i]
            for word in strs:
                if word[i] != char:
                    return res[:-1]
        
        return res
            