class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        moi = {}
        for i in s:
            moi[i]= moi.get(i, 0) + 1

        for i in t:
            if moi.get(i, 0) == 0:
                return False
            moi[i] -= 1
        return True
if __name__ == "__main__":
    print(Solution().isAnagram("anagram", "nagaram"))