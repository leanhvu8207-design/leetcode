class Solution:
    def isPalindrome(self, s: str) -> bool:
        new = "".join(c.lower() for c in s if c.isalnum())
        if len(new)<2: return True
        n = len(new) - 1
        for i in range(len(new)//2):
            if new[i] != new[n-i]:
                return False
        return True
