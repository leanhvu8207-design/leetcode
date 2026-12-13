class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        r = ""
        n = min(len(s) for s in strs)
        for i in range(n):
            char = strs[0][i]
            for j in range(1, len(strs)):
                if strs[j][i] != char:
                    return r
            r += char
        return r