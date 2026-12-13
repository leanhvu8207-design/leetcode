class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        h = {}
        usd_t = set()
        for c1, c2 in zip(s, t):
            if c1 in h:
                if h[c1] != c2:
                    return False
            else:
                if c2 in usd_t:
                    return False
                h[c1] = c2
                usd_t.add(c2)
        return True
        