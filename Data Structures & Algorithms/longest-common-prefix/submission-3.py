class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return None
        
        res = ''
        min_word = min(strs, key=lambda x: len(x))
        for i in range(len(min_word)):
            res += min_word[i]
            for s in strs:
                if not s.startswith(res):
                    return res[:-1]
        
        return res
            