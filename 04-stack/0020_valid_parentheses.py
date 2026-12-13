class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0: return False
        h = {')': '(', '}': '{', ']': '['}
        k = []
        for i in s:
            if i in h:
                if not k or k.pop() != h[i]:
                    return False
            else:
                k.append(i)
        return not k