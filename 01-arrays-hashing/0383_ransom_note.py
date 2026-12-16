class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        list_ran = set(ransomNote)
        for kw in list_ran:
            if ransomNote.count(kw) > magazine.count(kw):
                return False
        return True